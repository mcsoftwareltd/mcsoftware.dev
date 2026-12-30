#!/usr/bin/env python3
"""Check the standalone Toffee site served from _site-toffee with Playwright."""
import argparse
from pathlib import Path
from urllib.parse import urlsplit

from playwright.sync_api import expect, sync_playwright

STUDIO = "https://studio.gettoffee.app"
LANDING_PACKS = STUDIO + "/api/v1/landing-packs"


def check_canvas_invitation(page, base):
    address = base + "join/"
    link = page.get_by_role("link", name="Open in Toffee")
    page.goto(address)
    expect(page.locator("#hint")).to_be_visible()
    expect(page.locator("a[href]")).to_have_count(0)
    for fragment in ("ABCD2345", "b7man2pt"):
        page.goto(address + "#" + fragment)
        expect(link).to_have_attribute("href", "toffee-beta://invite#" + fragment.upper())
        expect(page.locator("code")).to_have_text(fragment.upper())
    for suffix in ("#ABCD2345#extra", "#ABCD234", "#ABCD%2345", "?next=other#ABCD2345"):
        page.goto(address + suffix)
        expect(page.locator("#hint")).to_be_visible()
        expect(page.locator("a[href]")).to_have_count(0)
        expect(page.locator("code")).to_be_empty()


def check_landing_packs(page, base):
    first = {"title": "Tea <b>break</b>", "artist": "Dot & Ink", "website": "https://dot.example/",
             "image": "/api/v1/landing-packs/" + "a" * 32 + ".png", "price": "$3.99"}
    second = {"title": "Slow Sundays", "artist": "Bluebell Illustration", "website": "https://bluebell.example/",
              "image": "/api/v1/landing-packs/" + "b" * 32 + ".png"}
    unsafe = dict(first, title="Unsafe pack", website="javascript:alert(1)")
    missing = dict(first, image="/api/v1/landing-packs/" + "c" * 32 + ".png")
    empty = {"version": 1, "packs": []}
    cors = {"Access-Control-Allow-Origin": "*"}

    def serve(route):
        if route.request.url == LANDING_PACKS and feed is not None:
            return route.fulfill(json=feed, headers=cors)
        if route.request.url in (STUDIO + first["image"], STUDIO + second["image"]):
            return route.fulfill(path=Path(__file__).resolve().parents[1] / "_site-toffee/art/heart.png", headers=cors)
        route.abort()

    page.route(STUDIO + "/**", serve)
    page.route("https://*.example/**", lambda route: route.abort())
    page.set_viewport_size({"width": 320, "height": 844})
    rows = page.locator("#stickers .packs > li")
    caption = page.locator("#stickers figcaption")
    for feed in (empty, None, {"version": 1, "packs": [unsafe]}, {"version": 2, "packs": [first]}):
        with page.expect_request(LANDING_PACKS):
            page.goto(base, wait_until="networkidle")
        expect(rows).to_have_text(["Basics", "Memes", "Christmas 3D"])
        expect(caption).to_be_visible()

    feed = {"version": 1, "packs": [first, unsafe, second]}
    page.reload()
    expect(rows).to_have_count(2)
    expect(caption).to_be_hidden()
    for pack in (first, second):
        row = rows.filter(has_text=pack["title"])
        link = row.get_by_role("link", name=pack["artist"], exact=True)
        expect(link).to_have_attribute("href", pack["website"])
        image = row.locator("img")
        image.scroll_into_view_if_needed()
        expect(image).to_have_js_property("src", STUDIO + pack["image"])
        expect(image).not_to_have_js_property("naturalWidth", 0)
    expect(page.locator("#stickers b")).to_have_count(0)
    expect(page.locator("#stickers")).not_to_contain_text(first["price"])
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), "Artist packs overflow at 320px"
    feed = {"version": 1, "packs": [missing]}
    with page.expect_request(STUDIO + missing["image"]):
        page.goto(base + "?image=missing#stickers", wait_until="networkidle")
        page.locator("#stickers").scroll_into_view_if_needed()
    expect(rows).to_have_text(["Basics", "Memes", "Christmas 3D"])
    expect(caption).to_be_visible()
    feed = empty
    page.goto(base)


def check_layout(page):
    for width in (320, 390, 440, 441, 640, 641, 820, 834, 1440):
        page.set_viewport_size({"width": width, "height": 844})
        # WebKit can report the new viewport before it applies the media queries.
        links = ["Support"]
        if width > 640:
            links = ["How it works", "Support", "Toffee Studio"]
        expect(page.locator("header nav a:visible")).to_have_text(links)
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), f"Overflow at {width}px"
        for row in page.locator(".access .actions").all():
            ios, android = row.locator(":scope > :visible").all()
            left, right = ios.bounding_box(), android.bounding_box()
            assert left["x"] + left["width"] < right["x"] and left["y"] == right["y"], width
            assert left["height"] == right["height"] and right["height"] >= 44, width
            if android.locator("img").count():
                badge = android.locator("img").bounding_box()
                assert badge["height"] >= 28 and abs(badge["width"] / badge["height"] - 270 / 80) < 0.01
                assert badge["x"] - (left["x"] + left["width"]) >= badge["height"] / 4
        sizes = page.locator(".preview button").evaluate_all(
            "buttons => buttons.map(b => [b.getAttribute('aria-label'), b.offsetWidth, b.offsetHeight])"
        )
        assert len(sizes) == 7 and all(min(w, h) >= 44 for _, w, h in sizes), (width, sizes)


def check_access(page):
    first, last = page.locator(".access a.button:first-child").all()
    android = page.locator('.access button[aria-controls="android-sheet"]')
    if page.locator(".play").count():
        expect(android).to_have_count(0)
        expect(page.locator("#android-sheet, .android-fallback")).to_have_count(0)
        android = page.get_by_role("link", name="Pre-register on Google Play", exact=True)
        for link in android.all():
            expect(link).to_have_attribute("href", "https://play.google.com/store/apps/details?id=app.gettoffee.android")
            expect(link.locator("img")).not_to_have_js_property("naturalWidth", 0)
    else:
        expect(page.locator("#android-sheet form")).to_have_count(1)
        expect(page.locator('a[href^="https://play.google.com/"]')).to_have_count(0)
    expect(android).to_have_count(2)
    first.focus()
    # macOS WebKit includes links in keyboard navigation with Option-Tab.
    key = "Alt+Tab" if page.context.browser.browser_type.name == "webkit" else "Tab"
    page.keyboard.press(key)
    expect(android.first).to_be_focused()
    expect(first).to_be_visible()
    expect(last).to_have_attribute("href", first.get_attribute("href"))
    page.goto(page.url + "#free")
    answer = page.locator("#free p")
    expect(answer).to_be_in_viewport()
    expect(last).to_be_in_viewport()
    page.locator("#free summary").press("Space")
    expect(answer).to_be_hidden()
    page.reload()
    expect(answer).to_be_visible()


def check_preview(page):
    note = page.get_by_role("textbox", name="Edit the sample note")
    mirror = page.locator("[data-mirror]")
    status = page.locator("#note-status")
    original = note.input_value()
    page.get_by_role("button", name="Edit note").press("Enter")
    expect(note).to_be_focused()
    expect(status).to_be_empty()
    note.fill("See you!")
    expect(status).to_be_empty()
    expect(page.locator(".tray .hint")).to_be_visible()
    message = "See you at the park at five!"
    note.fill(message)
    expect(mirror).to_have_text(message)
    expect(status).to_be_empty()
    assert mirror.evaluate("""el => {
        // A trailing space can create a separate client rect on the same line.
        const sample = el.cloneNode(true)
        sample.style.height = 'auto'
        el.after(sample)
        const lines = sample.offsetHeight / parseFloat(getComputedStyle(sample).lineHeight)
        sample.remove()
        return Math.round(lines) === 2
    }"""), "Expected two lines in the widget"
    assert page.locator("#message, [data-mirror]").evaluate_all("""nodes => nodes.every(
        n => n.scrollHeight <= n.clientHeight + 1 && n.scrollWidth <= n.clientWidth + 1
    )"""), "The sample is clipped"
    note.press("x")
    expect(note).to_have_value(message)
    expect(status).to_contain_text("Limit reached.")
    expect(status).to_be_visible()
    stickers = page.locator(".note .sticker")
    expect(stickers).to_have_count(2)
    default_sticker = stickers.first.evaluate("img => img.src")
    for choice in page.locator(".tray [aria-pressed]").all():
        choice.click()
        expect(choice).to_have_attribute("aria-pressed", "true")
        source = choice.locator("img").evaluate("img => img.src")
        for sticker in stickers.all():
            expect(sticker).to_have_js_property("src", source)
            assert not sticker.evaluate("el => el.getAnimations().length"), "Reduced motion ignored"
    page.locator(".reset").press("Enter")
    expect(note).to_have_value(original)
    expect(mirror).to_have_text(original)
    for sticker in stickers.all():
        expect(sticker).to_have_js_property("src", default_sticker)


def check_demo(page, simulate_failure=False):
    watch = page.locator(".watch")
    video = page.locator("#demo video")
    url = watch.evaluate("link => link.href")
    if simulate_failure:
        page.route(url, lambda route: route.fulfill(status=404))
    watch.press("Enter")
    if simulate_failure:
        retry = page.get_by_role("button", name="Retry")
        expect(retry).to_be_focused()
        expect(page.locator(".playback-error a")).to_have_attribute("href", watch.get_attribute("href"))
        page.unroute(url)
        retry.press("Enter")
    expect(video).to_be_visible()
    page.wait_for_function("document.querySelector('video').currentTime > 0", timeout=10000)
    page.keyboard.press("Escape")
    expect(page.locator("dialog#demo")).to_be_hidden()
    expect(watch).to_be_focused()
    expect(video).to_have_js_property("paused", True)


def check_android(page, repeat=False):
    if page.locator(".play").count():
        return
    triggers = page.locator('.access button[aria-controls="android-sheet"]')
    trigger = triggers.last if repeat else triggers.first
    signup = page.locator("dialog#android-sheet")
    expect(trigger).to_have_accessible_name("Get an Android launch email")
    expect(signup).to_be_hidden()
    trigger.press("Enter")
    expect(signup).to_be_visible()
    expect(signup).to_have_accessible_name("Toffee for Android")
    expect(signup.locator("#android-title")).to_be_focused()
    page.keyboard.press("Escape")
    expect(signup).to_be_hidden()
    expect(trigger).to_be_focused()
    trigger.press("Space")
    expect(signup.locator("a")).to_have_attribute("href", "privacy/index.html#android")
    field = signup.get_by_role("textbox", name="Email address")
    button = signup.get_by_role("button", name="Notify me")
    status = signup.locator("[role=status]")
    email = "android+preview@example.invalid"

    # All network traffic is already intercepted in check_analytics. Capture fetch options too.
    page.evaluate("""() => {
        window.attempts = []
        window.fetch = async (...args) => {
            const request = new Request(...args)
            attempts.push([request.url, request.method, request.credentials, request.redirect, request.referrerPolicy,
                           request.headers.get('content-type').split(';')[0], await request.json()])
            return new Response(null, {status: window.reply})
        }
    }""")
    field.fill("invalid")
    field.press("Enter")
    assert field.evaluate("input => !input.validity.valid")
    assert page.evaluate("attempts.length") == 0

    field.fill(email)
    replies = [204] if repeat else [400, 429, 503, 200, 307, 204]
    errors = {400: "Check your email", 429: "Too many attempts"}
    for code in replies:
        page.evaluate("code => { window.reply = code }", code)
        if repeat:
            button.click()
        else:
            field.press("Enter")
        if code != 204:
            expect(button).to_be_enabled()
            expect(field).to_have_value(email)
            expect(status).to_contain_text(errors.get(code, "could not save"))
    expect(status).to_contain_text("one email")
    expect(status).to_be_focused()
    confirmation = status.inner_text()
    signup.get_by_role("button", name="Close Android signup").click()
    expect(signup).to_be_hidden()
    expect(trigger).to_be_focused()
    trigger = triggers.first if repeat else triggers.last
    trigger.press("Enter")
    expect(status).to_be_visible()
    expect(status).to_have_text(confirmation)
    expect(signup.locator("form:has(input[type=email])")).to_be_hidden()
    page.keyboard.press("Escape")
    expect(trigger).to_be_focused()
    expected = ["https://studio.gettoffee.app/api/v1/android-launch", "POST",
                "omit", "error", "no-referrer", "application/json", {"email": email}]
    assert page.evaluate("attempts") == [expected] * len(replies)
    assert email not in page.url and email not in page.evaluate("JSON.stringify(window.dataLayer)")
    return confirmation


def check_analytics(page, tag_id):
    # Exercise the real hostname guard without sending visits to Google or the live site.
    site = Path(__file__).resolve().parents[1] / "_site-toffee"
    origin = "https://gettoffee.app/"
    tag = f"https://www.googletagmanager.com/gtag/js?id={tag_id}"
    requests = []

    def serve(route):
        url = route.request.url
        if url.startswith(STUDIO + "/"):
            return route.fallback()
        if url.startswith(origin):
            path = urlsplit(url).path
            if path.endswith("/"):
                path += "index.html"
            route.fulfill(path=site / path.lstrip("/"))
        else:
            requests.append(url)
            route.fulfill(content_type="application/javascript", body="")

    def check_view(count):
        assert requests == [tag] * count, requests
        configs = page.evaluate("""window.dataLayer.filter(c => c[0] === 'config')
            .map(c => [c[1], c[2].page_location])""")
        assert configs == [[tag_id, origin]], configs

    def check_invites(allowed):
        expected = []
        links = page.locator(".access a:visible")
        for link in [*links.all(), page.get_by_role("link", name="Email support")]:
            link.click()
            if allowed and link.evaluate("a => a.matches('.access a.button') && a.protocol === 'mailto:'"):
                expected.append(["event", "beta_invite_click"])
            events = page.evaluate("""(window.dataLayer || []).filter(c => c[0] === 'event')
                .map(c => Array.from(c))""")
            assert events == expected, events

    # Let the normal click handlers run without opening Mail or a store page.
    page.add_init_script("""window.addEventListener('click', e => {
        if (e.target.closest('a')) e.preventDefault()
    })""")
    page.route("**/*", serve)
    page.goto(origin + "?example=private#main")
    prompt = page.locator("#analytics")
    settings = page.locator("#cookie-settings")
    decline = prompt.locator('button[value="decline"]')
    expect(prompt).to_be_visible()
    decline.click()
    page.reload()
    expect(prompt).to_be_hidden()
    check_invites(False)
    assert not requests, requests

    settings.click()
    with page.expect_response(tag):
        prompt.locator('button[value="allow"]').click()
    check_view(1)
    check_invites(True)
    confirmation = check_android(page)
    page.goto(origin + "privacy/")
    check_canvas_invitation(page, origin)
    assert requests == [tag], requests
    page.goto(origin + "#android")
    expect(prompt).to_be_hidden()
    check_view(2)
    duplicate = check_android(page, repeat=True)
    assert duplicate == confirmation
    settings.click()
    decline.click()
    assert page.evaluate("id => window['ga-disable-' + id] === true", tag_id)
    check_invites(False)
    page.reload()
    expect(prompt).to_be_hidden()
    assert requests == [tag, tag], requests


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-url", default="http://127.0.0.1:4001")
    engine = parser.add_mutually_exclusive_group()
    engine.add_argument("--browser", help="Installed Chromium or Chrome executable")
    engine.add_argument("--webkit", action="store_true", help="Run in Playwright WebKit")
    args = parser.parse_args()
    base = args.base_url.rstrip("/") + "/"
    with sync_playwright() as playwright:
        browser_type = playwright.webkit if args.webkit else playwright.chromium
        browser = browser_type.launch(executable_path=args.browser)
        page = browser.new_page(reduced_motion="reduce")
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        check_landing_packs(page, base)
        if urlsplit(base).hostname == "127.0.0.1":
            expect(page.locator("#analytics")).to_be_hidden()
        check_layout(page)
        page.set_viewport_size({"width": 390, "height": 844})
        check_access(page)
        check_preview(page)
        check_demo(page, simulate_failure=True)
        page.reload()
        check_demo(page)
        page.goto(base + "privacy/")
        page.locator("header .help").click()
        expect(page.locator("#support")).to_be_in_viewport()
        tag_id = page.locator("#analytics").get_attribute("data-id")
        assert tag_id and tag_id.startswith("G-"), tag_id
        check_analytics(page, tag_id)
        assert not errors, errors

        phone = browser.new_page(**playwright.devices["Pixel 7"])
        phone.route("https://studio.gettoffee.app/**", lambda route: route.abort())
        phone.goto(base)
        for button in phone.locator(".pitch .access .actions > :visible").all():
            expect(button).to_be_in_viewport(ratio=1)
        if phone.locator("#android-sheet").count():
            expect(phone.locator("#android-sheet")).to_be_hidden()
            phone.locator('.pitch button[aria-controls="android-sheet"]').tap()
            expect(phone.locator("#android-sheet input")).to_be_in_viewport(ratio=1)
        phone.close()

        fallback = browser.new_page(java_script_enabled=False)
        fallback.route(STUDIO + "/**", lambda route: route.abort())
        fallback.goto(base)
        expect(fallback.locator("#message")).not_to_be_editable()
        expect(fallback.locator(".tray")).to_be_hidden()
        expect(fallback.locator(".watch")).to_have_attribute("href", fallback.locator("video").get_attribute("src"))
        if fallback.locator(".play").count():
            expect(fallback.get_by_role("link", name="Pre-register on Google Play")).to_have_count(2)
        else:
            guidance = fallback.locator("details.android-fallback")
            expect(guidance).to_have_count(2)
            for details in guidance.all():
                expect(details.locator("summary")).to_have_text("Get an Android launch email")
                details.locator("summary").click()
                expect(details.get_by_text("JavaScript")).to_be_visible()
            expect(fallback.locator("#android-sheet")).to_be_hidden()
        fallback.locator("#free summary").click()
        expect(fallback.locator("#free p")).to_be_visible()
        browser.close()
    print(f"{browser_type.name} passed packs, layout, invites, preview, demo recovery, support, analytics and no-JS checks.")


if __name__ == "__main__":
    main()

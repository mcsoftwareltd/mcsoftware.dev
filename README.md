# mcsoftware.dev

Landing page for MC Software ltd. Built with Jekyll, hosted on GitHub Pages.

## Local development

```sh
bundle install
bundle exec jekyll serve
```

Site runs at http://localhost:4000.

## Adding a project

1. Add an entry to `_data/projects.yml`.
2. Drop the app icon into `assets/images/<slug>/`.
3. Add genuine store screenshots under `assets/store/<slug>/` and their dimensions, alt text and original URLs to `_data/store_media.json`.
4. The home page picks up the app and its screenshot shelf automatically. See [the gallery component guide](docs/app-galleries.md) for product-page usage and verification.

## Editing legal pages

EchoAI privacy/terms live at `echoai/privacy.md` and `echoai/terms.md`. Edit the Markdown directly.

JuiceBox is served from `juicebox/` as standalone static HTML. Its privacy policy and terms retain their `.html` paths. The support link is `https://mcsoftware.dev/juicebox/#support`. Keep these URLs in sync with the app and App Store listing; preserve any redirects for links embedded in previous app versions. Run `python3 scripts/check-juicebox.py _site` after building with Jekyll to check the pages and local assets.

## Deploying

Push to `main`. GitHub Pages builds automatically.

## Toffee

`scripts/build-toffee` builds the standalone [Toffee](https://gettoffee.app/) site in `_site-toffee/`. It stages the files in `_toffee/` alongside the existing app icon, video, privacy policy and project data. Run `bundle exec ruby scripts/check-toffee.rb` to verify the result. To preview locally, run `python3 -m http.server 4001 --bind 127.0.0.1 --directory _site-toffee`.

Use an independent static deployment for `gettoffee.app`. Copy the contents of `_site-toffee/` to the root of `mcsoftwareltd/gettoffee.app` on `main`. Preserve the live `storefront.json` artist schedule, `README.md` and `CNAME` in that repository. Keep the portfolio's root CNAME set to `mcsoftware.dev` and its `/lovelynotes/` and `/lovelynotes/privacy/` routes intact. Before shipping app builds, verify HTTPS at the root, `/#support` and `/privacy/`.

In `_data/projects.yml`, the dashboard URL points to the authenticated Toffee Studio root. Signed-out visitors are asked to sign in there. The landing page never receives account credentials or artist uploads. The interactive note stays in the page and resets on reload. Use `beta_request` until a public TestFlight link is confirmed, then replace that key with `testflight`. Use `app_store` for release and remove the beta key.

The Android signup opens only from the Looking for Android button. The local Android robot SVG comes from [Google](https://developer.android.com/static/images/brand/android-head_flat.svg) with a scaling viewBox and attribution in the footer. Publish it with its privacy notice only after approval and activation of the private Studio endpoint at `/api/v1/android-launch`. The browser checks simulate responses without submitting addresses. Keep analytics form tracking off. A signup succeeds only on HTTP 204, including duplicates. A static preview alone cannot store signups.

The widget preview follows the [Locket welcome screen on Mobbin](https://mobbin.com/explore/screens/4780f66d-0f0d-4f78-bd00-8b16382aa380). The illustrated artist section draws on [Mobbin's landing-page examples](https://mobbin.com/explore/sites/sections/landing-page). Artwork comes from Toffee, Toffee Studio's sticker sheet and the Basics pack, with the Fluent Emoji licence in `_toffee/art/`.

The shared `assets/images/lovelynotes/icon.png` is the default iOS rendition of `ToffeeSweetSpot.icon`. The candy and grid come from the app icon layers. How it works uses iPhone simulator captures of My boards and the editor with sample notes. To replace them, export the screens without a bezel at 706 by 1535 pixels as `boards.webp` and `canvas.webp`. The stylesheet adds `iphone.webp` from the Toffee onboarding prototype. Only the headline uses the local DynaPuff subset. Its licence is in `_toffee/fonts/`.

The portfolio links to the standalone demo and poster published from `_toffee/art/exchange.mp4` and `_toffee/art/exchange.webp`. Keep the original `art/demo.mp4` available for old links. The portfolio gallery uses framed WebPs in `assets/store/lovelynotes/` so the full-size image links include the bezel. To check the local preview with Playwright, run `python3 scripts/check-toffee-browser.py --webkit` and repeat with `--browser` followed by the path to Chrome for H.264 playback.

**Support real artists** reads the public `api/v1/landing-packs` feed from the configured Toffee Studio URL on each visit. Toffee Studio controls permission, dates and public availability through **Website feature** on the pack. No site rebuild is needed for a new pack. When no feature is available, the site shows its own credited examples. The browser checks use local fixtures for Studio and never publish data.

Open [Toffee in Google Analytics](https://analytics.google.com/analytics/web/#/a385986377p569650347/reports/intelligenthome) for visitor and view counts. Only the public home page loads the tag, after the visitor allows analytics cookies. The measurement ID lives in `_toffee/_config.yml`. Keep enhanced measurement off on the web stream. The browser checks intercept the tag request so test visits stay out of the reports.

In the Events report, find `beta_invite_click`. Total users counts distinct visitors who clicked either email invite button. Event count includes repeat clicks. Neither metric confirms that an email was sent.

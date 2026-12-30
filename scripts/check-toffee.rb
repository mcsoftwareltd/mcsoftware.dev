# Run with bundle exec ruby scripts/check-toffee.rb after scripts/build-toffee.
require "nokogiri"
require "uri"

Dir.chdir(File.expand_path("../_site-toffee", __dir__))
origin = "https://gettoffee.app"
abort "Wrong deployment domain" unless File.read("CNAME").strip == URI(origin).host
header = File.binread("art/share.png", 24) if File.file?("art/share.png")
abort "Expected a 1200x630 PNG at art/share.png" unless
  header&.unpack("a8Na4NN") == ["\x89PNG\r\n\x1a\n".b, 13, "IHDR", 1200, 630]

pages = ["/", "/privacy/", "/terms/"].to_h do |path|
  html = File.read(".#{path}index.html", encoding: "UTF-8")
  page = Nokogiri::HTML5.parse(html, max_errors: 12)
  abort page.errors.join("\n") unless page.errors.empty?
  abort "Wrong canonical URL: #{path}" unless page.at_css("link[rel=canonical]")["href"] == origin + path
  ids = page.css("[id]").map { |node| node["id"] }
  abort "Duplicate ids: #{path}" unless ids.uniq == ids
  [path, page]
end

pages.each do |path, page|
  page.css("[href], [src], [poster]").each do |node|
    (node.keys & %w[href src poster]).each do |attribute|
      url = URI.join(origin + path, node[attribute])
      next if url.scheme == "mailto"
      abort "Insecure: #{url}" unless url.scheme == "https"
      next if url.host != URI(origin).host
      url.path = url.path.delete_suffix("index.html")
      if pages.key?(url.path)
        abort "Missing target: #{url}" if url.fragment && !pages[url.path].at_css("##{url.fragment}")
      else
        abort "Missing asset: #{url}" unless File.file?(".#{url.path}")
      end
    end
  end
  abort "Unexpected app icons link: #{path}" if page.at_css('header a[href$="#icons"]')
  studio = page.at_css('header a[href="https://studio.gettoffee.app/"]')
  abort "Incorrect Toffee Studio link: #{path}" unless studio&.text == "Toffee Studio"
  support = page.at_css('header a[href$="#support"]')
  abort "Incorrect Support link: #{path}" unless support&.text == "Support" &&
    URI.join(origin + path, support["href"]).to_s.sub("/index.html#", "/#") == origin + "/#support"
  %w[link[rel=icon] link[rel=apple-touch-icon] .logo>img].each do |selector|
    node = page.at_css(selector)
    abort "Wrong Toffee icon: #{path} #{selector}" unless node && URI.join(origin + path, node["href"] || node["src"]).to_s == origin + "/art/icon.png"
  end

  meta = lambda do |key|
    attribute = key.start_with?("og:") ? "property" : "name"
    tags = page.css("head meta[#{attribute}='#{key}']")
    abort "Missing, empty or duplicate #{key}: #{path}" unless tags.size == 1 && !tags.first["content"].to_s.strip.empty?
    tags.first["content"]
  end
  {
    "og:url" => origin + path, "og:site_name" => "Toffee", "og:type" => "website",
    "og:title" => page.at_css("head title").text, "og:description" => meta.call("description"),
    "og:image:secure_url" => meta.call("og:image"),
    "og:image" => origin + "/art/share.png", "og:image:type" => "image/png",
    "og:image:width" => "1200", "og:image:height" => "630", "twitter:card" => "summary_large_image"
  }.each do |key, expected|
    abort "Wrong #{key}: #{path}" unless meta.call(key) == expected
  end
  %w[title description image image:alt].each do |key|
    abort "Mismatched twitter:#{key}: #{path}" unless meta.call("twitter:#{key}") == meta.call("og:#{key}")
  end
end
home = pages.fetch("/")
abort "Unexpected icon picker" if home.at_css("#icons")
abort "Missing framed app screenshots" unless home.css('#how .device > img[alt]:not([alt=""])').size == 2 && File.file?("art/iphone.webp")
rules = pages.fetch("/terms/")
abort "Missing sharing rules" unless home.at_css('footer a[href="terms/index.html"]') && rules.text.include?("daily status")
abort "Missing reporting route" unless rules.at_css('#report') && rules.at_css('a[href^="mailto:matteo@mcsoftware.dev"]')
abort "Missing app licence" unless rules.at_css('a[href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/"]')
abort "Wrong Toffee icon in preview or steps" unless home.at_css('.phone image[href="art/icon.png"]') &&
  home.at_css('.steps img[src="art/icon.png"]')
abort "Artist link missing" unless home.at_css('#artists a[href="https://studio.gettoffee.app/"]')&.text == "Toffee Studio"
abort "Missing support" unless home.at_css('#support a[href^="mailto:"]')
abort "Unexpected free plan link" if home.at_css('.pitch a[href="#free"]')
abort "Missing free plan FAQ" unless home.at_css('#support details#free summary')
hero = home.at_css(".pitch .access a.button")
closing = home.at_css("#free + .access a.button")
abort "Missing or mismatched access links" unless hero && closing && hero["href"] == closing["href"] && hero.text == closing.text
abort "Email address displayed on the landing page" if home.at_css("body").text.match?(/\S+@\S+\.\S+/)
if hero["href"].start_with?("mailto:")
  address, query = hero["href"].delete_prefix("mailto:").split("?", 2)
  fields = URI.decode_www_form(query.to_s).to_h
  abort "Missing beta email details" unless [hero, closing].all? { |link| link["aria-label"] == "Request an iPhone and iPad beta invite by email" } &&
    hero.text == "iPhone and iPad" && address.match?(/\A[^@\s]+@[^@\s]+\.[^@\s]+\z/) &&
    !fields["subject"].to_s.empty? && fields["body"] == "I would like to try the Toffee beta."
else
  abort "Unexpected access destination" unless hero["href"].start_with?("https://testflight.apple.com/join/", "https://apps.apple.com/")
  abort "Stale beta email instructions" if hero["data-beta-invite"]
end
android = home.at_css(".pitch .access #android")
closing_android = home.at_css("#support .access a[aria-label*=Android]")
abort "Missing or mismatched Android invites" unless android && closing_android &&
  android["href"] == closing_android["href"] && android["href"].start_with?("mailto:") &&
  android.text == "Android" && android["aria-label"] == "Request an Android beta invite by email"
recipient, query = android["href"].delete_prefix("mailto:").split("?", 2)
abort "Wrong Android invite recipient" if address && recipient != address
abort "Incorrect Android invite draft" unless URI.decode_www_form(query.to_s).to_h == {
  "subject" => "Toffee Android beta invite", "body" => "I would like to try the Toffee beta on Android."
}
abort "Legacy Android signup still present" if home.at_css('input[type=email], form[action], #android-sheet') ||
  File.read("toffee.js").include?("/api/v1/android-launch")
privacy = pages.fetch("/privacy/")
abort "Missing Android beta notice" unless [home, privacy].all? { |page|
  page.at_css('a[href="https://beta-toffee-v2.fly.dev/android/privacy.html"]')
}
abort "Missing previous launch commitments" unless privacy.at_css("#android") &&
  privacy.text.include?("one email when Toffee launches on Android") && privacy.text.include?("12 months")
abort "Demo link should appear only in the hero" unless home.css(".watch").length == 1 && home.at_css(".pitch .watch")
abort "Incorrect initial widget" unless home.at_css("textarea").text == home.at_css("[data-mirror]").text
abort "Missing sample stickers" unless home.css(".tray [aria-pressed]").length == 5
video = home.at_css("dialog video[controls][playsinline]")
abort "Demo links do not match" unless video && video["poster"] && video["src"] == home.at_css(".watch")["href"] &&
  video["src"] == home.at_css(".playback-error a")&.[]("href")
puts "Toffee branding, icons, link previews, privacy policy, support, Toffee Studio, sample note, demo and all local URLs pass."

# Run with bundle exec ruby scripts/check-toffee.rb after scripts/build-toffee.
require "nokogiri"
require "uri"

Dir.chdir(File.expand_path("../_site-toffee", __dir__))
origin = "https://gettoffee.app"
abort "Wrong deployment domain" unless File.read("CNAME").strip == URI(origin).host
{"art/share.png" => [1200, 630], "art/toffee-favicon.png" => [96, 96], "apple-touch-icon.png" => [180, 180]}.each do |file, size|
  header = File.binread(file, 24) if File.file?(file)
  abort "Expected a #{size.join('x')} PNG at #{file}" unless
    header&.unpack("a8Na4NN") == ["\x89PNG\r\n\x1a\n".b, 13, "IHDR", *size]
end
abort "Missing favicon.ico fallback" unless File.file?("favicon.ico") && File.binread("favicon.ico", 6).unpack("v3") == [0, 1, 3]

pages = ["/", "/privacy/", "/terms/", "/android/delete-account/", "/join/"].to_h do |path|
  html = File.read(".#{path}index.html", encoding: "UTF-8")
  page = Nokogiri::HTML5.parse(html, max_errors: 12)
  abort page.errors.join("\n") unless page.errors.empty?
  abort "Wrong canonical URL: #{path}" unless path == "/join/" || page.at_css("link[rel=canonical]")&.[]("href") == origin + path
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
  {
    'link[rel=icon][type="image/png"][sizes="96x96"]' => "/art/toffee-favicon.png",
    'link[rel=apple-touch-icon][sizes="180x180"]' => "/apple-touch-icon.png",
    ".logo>img" => "/art/icon.png"
  }.each do |selector, expected|
    node = page.at_css(selector)
    abort "Wrong Toffee icon: #{path} #{selector}" unless node && URI.join(origin + path, node["href"] || node["src"]).to_s == origin + expected
  end
  next if path == "/join/" # The invitation page has its own layout without navigation or social previews.

  abort "Unexpected app icons link: #{path}" if page.at_css('header a[href$="#icons"]')
  studio = page.at_css('header a[href="https://studio.gettoffee.app/"]')
  abort "Incorrect Toffee Studio link: #{path}" unless studio&.text == "Toffee Studio"
  support = page.at_css('header a[href$="#support"]')
  abort "Incorrect Support link: #{path}" unless support&.text == "Support" &&
    URI.join(origin + path, support["href"]).to_s.sub("/index.html#", "/#") == origin + "/#support"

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
privacy = pages.fetch("/privacy/")
deletion = pages.fetch("/android/delete-account/")
abort "Missing account deletion link" unless privacy.at_css('a[href="https://gettoffee.app/android/delete-account/"]')
request = deletion.at_css('article a[href^="mailto:"]')
abort "Missing deletion request" unless request && request["href"].include?("subject=Delete%20my%20Toffee%20account")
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
badge = "art/google-play-preregister.png"
abort "Missing Google Play badge" unless File.file?(badge) && File.binread(badge, 24).unpack("@16NN") == [270, 80]
play = home.css(".access a.play")
triggers = home.css('.access button[aria-controls="android-sheet"]')
if play.empty?
  abort "Missing Android launch email" unless triggers.size == 2 &&
    triggers.all? { |button| button.text == "Get an Android launch email" } &&
    home.css('.access .android-fallback summary').size == 2 &&
    home.css('#android-sheet form[action="https://studio.gettoffee.app/api/v1/android-launch"]').size == 1
  abort "Premature Google Play link" if home.at_css('a[href^="https://play.google.com/"]')
else
  abort "Unexpected Android signup" unless triggers.empty? && !home.at_css("#android-sheet, .android-fallback")
  abort "Incorrect Play pre-registration" unless play.size == 2 && play.all? { |link|
    link["href"] == "https://play.google.com/store/apps/details?id=app.gettoffee.android" &&
      link.at_css('img[alt="Pre-register on Google Play"]')&.[]("src") == badge && !link.key?("data-beta-invite")
  }
end
abort "Email address displayed on the landing page" if home.at_css("body").text.match?(/\S+@\S+\.\S+/)
if hero["href"].start_with?("mailto:")
  address, query = hero["href"].delete_prefix("mailto:").split("?", 2)
  fields = URI.decode_www_form(query.to_s).to_h
  abort "Missing beta email details" unless [hero, closing].all? { |link| link["aria-label"] == "Request an iOS beta invite by email" } &&
    hero.text == "Request an iOS beta invite" && address.match?(/\A[^@\s]+@[^@\s]+\.[^@\s]+\z/) &&
    !fields["subject"].to_s.empty? && fields["body"] == "I would like to try the Toffee beta."
else
  abort "Unexpected access destination" unless hero["href"].start_with?("https://testflight.apple.com/join/", "https://apps.apple.com/")
  abort "Stale beta email instructions" if home.at_css("[data-beta-invite]")
end
abort "Demo link should appear only in the hero" unless home.css(".watch").length == 1 && home.at_css(".pitch .watch")
abort "Incorrect initial widget" unless home.at_css("textarea").text == home.at_css("[data-mirror]").text
abort "Missing sample stickers" unless home.css(".tray [aria-pressed]").length == 5
video = home.at_css("dialog video[controls][playsinline]")
abort "Demo links do not match" unless video && video["poster"] && video["src"] == home.at_css(".watch")["href"] &&
  video["src"] == home.at_css(".playback-error a")&.[]("href")
puts "Toffee branding, icons, link previews, privacy policy, support, Toffee Studio, sample note, demo and all local URLs pass."

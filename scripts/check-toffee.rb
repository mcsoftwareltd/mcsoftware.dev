# Run with bundle exec ruby scripts/check-toffee.rb after scripts/build-toffee.
require "nokogiri"
require "uri"

Dir.chdir(File.expand_path("../_site-toffee", __dir__))
origin = "https://gettoffee.app"
abort "Wrong deployment domain" unless File.read("CNAME").strip == URI(origin).host
pages = ["/", "/privacy/"].to_h do |path|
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
  studio = page.at_css('header a[href="https://studio.gettoffee.app/"]')
  abort "Incorrect Artist Studio link: #{path}" unless studio&.text == "Artist Studio"
  support = page.at_css('header a[href$="#support"]')
  abort "Incorrect Support link: #{path}" unless support&.text == "Support" &&
    URI.join(origin + path, support["href"]).to_s.sub("/index.html#", "/#") == origin + "/#support"
  %w[link[rel=icon] link[rel=apple-touch-icon] .logo>img meta[property='og:image']].each do |selector|
    node = page.at_css(selector)
    abort "Wrong Toffee icon: #{path} #{selector}" unless node && URI.join(origin + path, node["href"] || node["src"] || node["content"]).to_s == origin + "/art/icon.png"
  end
end
home = pages.fetch("/")
icons = home.css(".icon-options button")
abort "Unexpected icon choices" unless icons.map { |button| button["aria-label"] } == ["Sticky Curl", "Snip", "Sticky Pudding", "Foil Star"]
abort "Icon previews missing" unless icons.map { |button| button.at_css("img")["src"] } == %w[icon snip sticky-pudding foil-star].map { |name| "art/#{name}.png" }
abort "Wrong default icon" unless icons.map { |button| button["aria-pressed"] } == %w[true false false false] &&
  home.at_css(".icon-sample .app-icon")["src"] == "art/icon.png" && home.at_css("[data-home-icon]")["href"] == "art/icon.png"
abort "Artist link missing" unless home.at_css('#artists a[href="https://studio.gettoffee.app/"]')&.text == "Artist Studio"
abort "Missing support" unless home.at_css('#support a[href^="mailto:"]')
abort "Missing free plan link" unless home.at_css('.pitch a[href="#free"]') && home.at_css('#support details#free summary')
hero = home.at_css(".pitch .access a.button")
closing = home.at_css("#free + .access a.button")
abort "Missing or mismatched access links" unless hero && closing && hero["href"] == closing["href"] && hero.text == closing.text
recipients = home.css(".access .recipient").map(&:text)
if hero["href"].start_with?("mailto:")
  address, query = hero["href"].delete_prefix("mailto:").split("?", 2)
  fields = URI.decode_www_form(query.to_s).to_h
  abort "Missing beta email details" unless hero.text == "Request a beta invite by email" && recipients == [address, address] &&
    !fields["subject"].to_s.empty? && fields["body"] == "I would like to try the Toffee beta."
else
  abort "Unexpected access destination" unless hero["href"].start_with?("https://testflight.apple.com/join/", "https://apps.apple.com/")
  abort "Stale beta email instructions" unless recipients.empty?
end
abort "Demo link should appear only in the hero" unless home.css(".watch").length == 1 && home.at_css(".pitch .watch")
abort "Incorrect initial widget" unless home.at_css("textarea").text == home.at_css("[data-mirror]").text
abort "Missing sample stickers" unless home.css(".tray [aria-pressed]").length == 5
video = home.at_css("dialog video[controls][playsinline]")
abort "Demo links do not match" unless video && video["poster"] && video["src"] == home.at_css(".watch")["href"] &&
  video["src"] == home.at_css(".playback-error a")&.[]("href")
puts "Toffee branding, icons, privacy policy, support, Artist Studio, sample note, demo and all local URLs pass."

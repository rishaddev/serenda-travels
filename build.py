"""Generate deployable English HTML from shared content and settings."""
from html import escape as esc
import json
from pathlib import Path
from urllib.parse import quote
from xml.etree.ElementTree import Element, SubElement, ElementTree
import cinema
from content import DESTINATIONS, SERVICES, IMAGE_SIZES

ROOT = Path(__file__).resolve().parent
PUBLIC = ROOT / "public"
CONFIG = json.loads((ROOT / "config.json").read_text())
IMAGES = "assets/images/"
SITE = CONFIG["origin"].rstrip("/") + "/" + CONFIG["base_path"].strip("/")
SITE = SITE.rstrip("/") + "/"
NAME = esc(CONFIG["name"])
WA = "https://wa.me/" + CONFIG["whatsapp"]
NAV = {"": "Home", "#destination-films": "Destinations", "#services": "Services", "#faq": "FAQ", "#contact": "Contact"}
PATHS = {
    "arrow": '<path d="M4 12h15m-6-6 6 6-6 6"/>',
    "left": '<path d="m15 18-6-6 6-6"/>',
    "right": '<path d="m9 18 6-6-6-6"/>',
    "down": '<path d="M12 4v15m6-6-6 6-6-6"/>',
    "menu": '<path d="M4 6h16M4 12h16M4 18h16"/>',
    "chat": '<path d="M20 11.5a8 8 0 0 1-11.6 7.2L4 20l1.3-4.4A8 8 0 1 1 20 11.5Z"/><path d="M8.5 11.5h.01m3.5 0h.01m3.5 0h.01" stroke-width="2.7"/>',
    "plane": '<path d="M21 3 3 10l7 3 3 8 8-18ZM10 13 21 3"/>',
    "pin": '<path d="M20 10c0 5-8 10-8 10S4 15 4 10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="2"/>',
    "route": '<circle cx="6" cy="18" r="2"/><circle cx="18" cy="6" r="2"/><path d="M8 18h8a3 3 0 0 0 0-6H8a3 3 0 0 1 0-6h8"/>',
    "compass": '<circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5 5-2Z"/>',
    "calendar": '<rect x="4" y="6" width="16" height="14" rx="2"/><path d="M8 4v4m8-4v4M4 10h16"/>',
    "car": '<path d="M4 17v2m16-2v2M4 12l2-6h12l2 6M4 12h16v5H4zm3 2.5h1m8 0h1"/>',
    "play": '<path d="m9 5 11 7-11 7z"/>',
    "pause": '<path d="M9 5v14m6-14v14"/>',
    "sound-on": '<path d="M4 10v4h4l5 4V6l-5 4H4Zm12 0a3 3 0 0 1 0 4m2-7a7 7 0 0 1 0 10"/>',
    "sound-off": '<path d="M4 10v4h4l5 4V6l-5 4H4Zm12 0 4 4m0-4-4 4"/>',
    "close": '<path d="m6 6 12 12M6 18 18 6"/>'
}
SPRITE = '<svg xmlns="http://www.w3.org/2000/svg" aria-hidden="true" style="display:none">' + "".join(
    f'<symbol id="i-{key}" viewBox="0 0 24 24">{path}</symbol>' for key, path in PATHS.items()) + "</svg>"

def icon(key):
    return f'<svg class="icon" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round"><use href="#i-{key}"/></svg>'

def button(href, label, outline=False, symbol="arrow"):
    return f'<a class="button{" outline" if outline else ""}" href="{href}">{label}{icon(symbol)}</a>'

def label(text):
    return f'<div class="eyebrow">{text}</div>'

def brand(base):
    image = f'<img class="brand-image" width="54" height="54" src="{base}{esc(CONFIG["logo"])}" alt="">' if CONFIG["logo"] else ""
    return f'<a class="brand" href="{base}en/" aria-label="{NAME} home">{image}<span><span class="brand-name">Serenda</span><span class="brand-sub">Travels</span></span></a>'

def photo(base, slug, css="", lazy=True):
    width, height = IMAGE_SIZES[slug]
    loading = 'loading="lazy"' if lazy else 'fetchpriority="high"'
    return f'<img class="{css}" src="{base}{IMAGES}destinations/{slug}.webp" width="{width}" height="{height}" alt="{esc(DESTINATIONS[slug][5])}" {loading}>'

def fleet():
    return '<div class="fleet">' + "".join(f'<div>{icon("car")}<h3>{esc(name)}</h3><span>Up to {count} passengers</span></div>' for name, count in CONFIG["vehicles"].items()) + '</div>'

def photo_cards(base):
    return '<div class="destination-grid">' + "".join(
        f'<a class="destination" href="{base}en/destinations/{slug}/">{photo(base, slug)}<div><small>{DESTINATIONS[slug][1]}</small><h3>{DESTINATIONS[slug][0]}</h3><p>{DESTINATIONS[slug][2]}</p></div>{icon("arrow")}</a>'
        for slug in ("mirissa", "ella", "sigiriya", "galle")) + "</div>"

def cta(base):
    return f'<section class="section cta"><div class="wrap"><h2>Your journey across Sri Lanka <em>starts here.</em></h2>{button(base+"en/contact/#quote","Contact Serenda Travels")}</div></section>'

def form(base):
    common = """
    <label class="wide"><span>Pickup location</span><input name="pickup" placeholder="e.g. Colombo Airport" maxlength="150" list="places" required></label>
    <label class="wide"><span>Destination</span><input name="destination" placeholder="e.g. Mirissa" maxlength="150" list="places" required></label>
    <label>Pickup date<input name="date" type="date" required></label>
    <label>Pickup time<input name="time" type="time" required></label>
    <label class="passenger-field">Passengers<input name="passengers" type="number" min="1" step="1" value="1" required></label>"""
    options = "".join(f'<option value="{esc(name)}" data-capacity="{count}">{esc(name)} · {count} passengers</option>' for name, count in CONFIG["vehicles"].items())
    return f'''<form class="full-form" id="quote" action="{WA}" method="get">
      <div class="fields">
        <label class="wide">Full name<input name="fullName" autocomplete="name" maxlength="100" required></label>
        {common}
        {cinema.places()}
        <label>Preferred vehicle<select name="vehicle"><option>No preference</option>{options}</select></label>
        <label>Journey<select name="journey"><option>One-way</option><option>Return</option></select></label>
        <label hidden>Return date<input name="returnDate" type="date" disabled></label>
        <label class="wide">Luggage information<textarea name="luggage" maxlength="300" placeholder="Number and size of bags"></textarea></label>
        <label class="wide">Additional message<textarea name="message" maxlength="800" placeholder="Flight number, stops or special pickup details"></textarea></label>
      </div>
      <button class="button" type="submit">Continue to WhatsApp {icon("chat")}</button>
      <p>Review and send your enquiry in WhatsApp. Your booking is confirmed only after Serenda Travels replies and confirms the arrangement.</p>
      <noscript><p>Enable JavaScript to prepare your enquiry, or <a class="text-link" href="{WA}">message us directly</a>.</p></noscript>
    </form>'''

def interior(base, title, intro, body, parent=False):
    crumb = f'<a href="{base}en/">Home</a> <span aria-hidden="true">/</span>'
    if parent:
        crumb += f' <a href="{base}en/destinations/">Destinations</a> <span aria-hidden="true">/</span>'
    return f'''<section class="interior"><div class="wrap"><nav aria-label="Breadcrumb" class="crumb">{crumb} <span aria-current="page">{esc(title)}</span></nav>
    {label("Serenda Travels · Sri Lanka")}<h1>{esc(title)}</h1><p>{esc(intro)}</p>{body}</div></section>'''

def page(route, title, desc, body, target=None, image="hero/mirissa-coast.webp"):
    cinematic = target is None and route in ("", "destinations/ella/")
    path = target or ("en/" + route + "index.html")
    base = ("/" + CONFIG["base_path"].strip("/") + "/").replace("//", "/") if target == "404.html" else "../" * path.count("/")
    canonical = SITE + ("en/" + route if target != "404.html" else "404.html")
    social_image = SITE + IMAGES + image
    nav = "".join(f'<a href="{base}en/{key}"{" aria-current=\"page\"" if not key and not route and target is None else ""}>{name}</a>' for key, name in NAV.items())
    footer_links = "".join(f'<li><a href="{base}en/{key}">{name}</a></li>' for key, name in NAV.items() if key)
    social_links = "".join(f'<li><a href="{esc(url)}">{esc(name)}</a></li>' for name, url in CONFIG["social"].items() if url)
    full_title = esc(title + " | " + CONFIG["name"])
    description = esc(desc)
    business = json.dumps({"@context":"https://schema.org","@type":"LocalBusiness","name":CONFIG["name"],"url":SITE+"en/","telephone":CONFIG["phone"],"email":CONFIG["email"],"address":{"@type":"PostalAddress","streetAddress":"26, Fathima Place","addressLocality":"Matara","addressCountry":"LK"},"areaServed":{"@type":"Country","name":"Sri Lanka"}}, ensure_ascii=False).replace("<","\\u003c")
    robots = '<meta name="robots" content="noindex">' if target == "404.html" else f'<link rel="alternate" hreflang="en" href="{canonical}"><link rel="alternate" hreflang="x-default" href="{canonical}">'
    markup = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title><meta name="description" content="{description}"><meta name="theme-color" content="#191523">
<link rel="canonical" href="{canonical}">{robots}
<meta property="og:type" content="website"><meta property="og:locale" content="en_LK"><meta property="og:site_name" content="{NAME}"><meta property="og:title" content="{full_title}"><meta property="og:description" content="{description}"><meta property="og:url" content="{canonical}"><meta property="og:image" content="{social_image}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{full_title}"><meta name="twitter:description" content="{description}"><meta name="twitter:image" content="{social_image}">
<link rel="icon" href="{base}assets/favicon.ico" type="image/svg+xml"><link rel="manifest" href="{base}manifest.json">
<link rel="stylesheet" href="{base}assets/css/fonts.css"><link rel="stylesheet" href="{base}assets/css/main.css"><link rel="stylesheet" href="{base}assets/css/cinema.css">
<script type="application/ld+json">{business}</script>
<script defer src="{base}assets/js/main.js"></script><script defer src="{base}assets/js/quotation.js"></script><script defer src="{base}assets/js/cinema.js"></script></head>
<body class="{"cinema-page" if cinematic else "cinema-secondary"}">{SPRITE}<a class="skip" href="#main">Skip to content</a>
<header class="header"><div class="wrap header-inner">{brand(base)}
<nav class="navigation" id="navigation" aria-label="Main navigation">{nav}</nav>
<div class="header-actions">{button(WA,"WhatsApp",True,"chat")}<button type="button" class="menu round" aria-controls="mobile-navigation" aria-haspopup="dialog" aria-expanded="false" aria-label="Open menu">{icon("menu")}</button></div></div></header>
<dialog class="mobile-navigation" id="mobile-navigation" aria-label="Site menu">
<div class="mobile-menu-content wrap">
<div class="mobile-menu-top">{brand(base)}<form method="dialog"><button type="submit" class="round" aria-label="Close menu" autofocus>{icon("close")}</button></form></div>
<nav aria-label="Mobile navigation">{nav}</nav>
<address class="mobile-menu-contact"><a href="{WA}">{esc(CONFIG["phone"])} · WhatsApp</a>
<a href="mailto:{esc(CONFIG["email"])}">{esc(CONFIG["email"])}</a><span>{esc(CONFIG["address"])}</span></address>
</div></dialog><main id="main">{body(base)}</main>
<footer class="footer"><div class="wrap"><div class="footer-grid"><div>{brand(base)}<p>{esc(CONFIG["tagline"])}</p></div>
<div><h2>Explore Serenda</h2><ul>{footer_links}</ul></div><div><h2>Get in touch</h2><address>{esc(CONFIG["address"])}<br>
<a href="{WA}">{esc(CONFIG["phone"])} · WhatsApp</a><br><a href="mailto:{esc(CONFIG["email"])}">{esc(CONFIG["email"])}</a></address><ul>{social_links}</ul></div>
</div><p class="copyright">© {NAME}. All rights reserved.</p></div></footer></body></html>'''
    file = PUBLIC / path
    if route == "" and file.exists():
        return
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(markup, encoding="utf-8")

def article(route, title, desc, intro, body, image=None):
    def render(base):
        return interior(base, title, intro, body(base), route.startswith("destinations/") and route != "destinations/") + (cta(base) if route != "contact/" else "")
    page(route, title, desc, render, image=image or "hero/mirissa-coast.webp")

PUBLIC.mkdir(exist_ok=True)
page("", "Private Transportation in Sri Lanka", "Book private airport transfers, hotel-to-hotel rides and islandwide transport in Sri Lanka. Request a quote from Serenda Travels on WhatsApp.", lambda b: cinema.home(b, icon, button, CONFIG))
article("about/", "About Serenda Travels", "Meet Serenda Travels, a private tourist transportation service based in Matara with islandwide Sri Lanka coverage.", "Based in Matara, Serenda Travels arranges private road transportation for visitors traveling across Sri Lanka.", lambda b: f'<h2>Travel smooth. Travel Serenda.</h2><p>We arrange airport pickups, hotel-to-hotel connections, long-distance journeys and multi-day transportation using our own and partner vehicles. Share where you need to be and when, and we’ll confirm the arrangement with you on WhatsApp.</p><a class="text-link" href="{b}en/services/">View our transportation services {icon("arrow")}</a>')
article("services/", "Private Transportation Services", "Explore private city transfers, intercity travel, long-distance road transfers and multi-day transport across Sri Lanka.", "Plan a private ride between airports, hotels, stations and destinations anywhere on the island.", lambda b: "".join(f'<section id="{key}"><h2>{title}</h2><p>{description} {details}</p><a class="text-link" href="{b}en/{href if key == "airport" else "contact/#quote"}">{"Airport transfer details" if key == "airport" else "Request a quote"} {icon("arrow")}</a></section>' for (key,title,description,_,href),details in zip(SERVICES,[
    "Share your flight and your pickup or drop-off address.",
    "Provide the entrance or a map pin when a hotel has more than one access point.",
    "Include the name of each town and your exact accommodation so we can confirm the route.",
    "Let us know about any intermediate stops and time-sensitive connections.",
    "Send a day-by-day list of pickups and drop-offs so we can quote the full transport arrangement."
])))
article("airport-transfers/", "Sri Lanka Airport Transfers", "Arrange a private Bandaranaike International Airport pickup or drop-off to Colombo, Negombo, the south coast or elsewhere in Sri Lanka.", "Private pickups and drop-offs at Bandaranaike International Airport (CMB), near Katunayake.", lambda b: f'<h2>Arriving in Sri Lanka</h2><p>Include your flight number, arrival date, destination, passenger count and luggage details. Serenda will confirm the pickup arrangement with you on WhatsApp.</p><h2>Heading to the airport</h2><p>Tell us your pickup address, departure terminal and the time you want to reach the airport. If your journey starts outside the airport area, share any planned stops.</p><a class="text-link" href="{b}en/contact/?pickup=Bandaranaike%20International%20Airport#quote">Request an airport pickup {icon("arrow")}</a>')
article("destinations/", "Sri Lanka Destinations", "Plan private transport to Colombo, Negombo, Galle, Mirissa, Ella, Kandy, Sigiriya, Bentota, Unawatuna and Yala.", "Browse popular routes from the coast to the hills, then tell us where you’re going.", lambda b: photo_cards(b) + '<h2>All featured destinations</h2><ul class="route-list">' + "".join(f'<li><a href="{slug}/">{details[0]}</a></li>' for slug, details in DESTINATIONS.items()) + "</ul>")
for slug, (name, region, intro, pickup, onward, alt) in DESTINATIONS.items():
    if slug == "ella":
        page("destinations/ella/", "Private Transfers to Ella", "Book a private ride to Ella from Colombo Airport or Kandy, or continue from Ella to Sri Lanka’s south coast.", lambda b: cinema.ella(b, icon, button), image="destinations/ella-film.webp")
        continue
    def destination_body(base, slug=slug, name=name, pickup=pickup, onward=onward):
        image = photo(base, slug, "article-photo") if slug in IMAGE_SIZES else ""
        return f'{image}<h2>Where to meet in {name}</h2><p>{pickup}</p><h2>Plan your onward transfer</h2><p>{onward}</p>{button(base+"en/contact/?destination="+quote(name)+"#quote","Get a transport quote")}'
    article(f"destinations/{slug}/", f"Private Transfers to {name}", f"Plan private transportation to {name}, Sri Lanka. {pickup.split('. ')[0].rstrip('.')}.", intro, destination_body,
            f"destinations/{slug}.webp" if slug in IMAGE_SIZES else None)
article("vehicles/", "Our Vehicle Options", "Compare Honda Shuttle, Toyota Prius, Toyota KDH and Nissan van passenger capacities for your private Sri Lanka transfer.", "Choose a preferred vehicle based on your group size, or leave the choice open when requesting your quote.", lambda b: fleet() + '<p>Passenger capacity excludes the driver. Describe your bags so we can confirm a suitable vehicle and check availability for your trip.</p>')
article("experiences/", "Customer Experiences", "Explore scenery from Sri Lanka’s private transport routes and plan your next ride with Serenda Travels.", "See some of the landscapes you can reach with a private transfer across Sri Lanka.", lambda b: '<h2>Scenes from across Sri Lanka</h2><p>Destination photography from Mirissa, Ella, Sigiriya and Galle.</p><div class="destination-grid">' + "".join(f'<button class="gallery-trigger" type="button">{photo(b,slug)}<span>{DESTINATIONS[slug][0]}</span></button>' for slug in IMAGE_SIZES) + f'</div><dialog class="lightbox" aria-label="Destination photograph"><div><p></p><form method="dialog"><button class="round" aria-label="Close photograph">{icon("close")}</button></form></div><img alt=""></dialog>')
article("contact/", "Request a Transport Quote", "Request a private Sri Lanka transport quote via WhatsApp. Share pickup, destination, date, passengers and preferred vehicle.", "Share a few details about your journey and continue to WhatsApp to send your enquiry.", lambda b: f'<div class="contact-grid"><div><h2>Contact Serenda Travels</h2><p>{esc(CONFIG["address"])}</p><p><a class="text-link" href="{WA}">{esc(CONFIG["phone"])} {icon("chat")}</a></p><p><a class="text-link" href="mailto:{esc(CONFIG["email"])}">{esc(CONFIG["email"])}</a></p></div>{form(b)}</div>')
page("missing/", "Page not found", "Return to Serenda Travels to find Sri Lanka transport services or request a quote.", lambda b: interior(b,"Page not found","The page may have moved.",button(b+"en/","Return home")), target="404.html")
# Root entry point works on any static host and at an arbitrary subdirectory.
(PUBLIC / "index.html").write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=en/"><link rel="canonical" href="{SITE}en/"><title>{NAME}</title><a href="en/">Continue to Serenda Travels</a></html>')
(PUBLIC / "manifest.json").write_text(json.dumps({"name":CONFIG["name"],"short_name":"Serenda","lang":"en","start_url":"./en/","display":"standalone","background_color":"#0d2521","theme_color":"#0d2521","icons":[{"src":"assets/favicon.ico","sizes":"any","type":"image/svg+xml"}]}, indent=2))
(PUBLIC / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n")
sitemap = Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
for file in sorted((PUBLIC / "en").rglob("index.html")):
    path = file.relative_to(PUBLIC).as_posix().removesuffix("index.html")
    SubElement(SubElement(sitemap, "url"), "loc").text = SITE + path
ElementTree(sitemap).write(PUBLIC / "sitemap.xml", encoding="utf-8", xml_declaration=True)

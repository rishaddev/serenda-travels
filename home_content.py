from html import escape
from urllib.parse import quote

QUESTIONS = (
    ("How do I get a quote?", "Enter your pickup, destination and travel date, then add your group and luggage details. Send the request on WhatsApp so we can confirm a price and availability."),
    ("Can you pick me up at Colombo Airport?", "Yes. Choose Bandaranaike International Airport (CMB) and include your flight number, arrival time and drop-off address."),
    ("Can we stop along the way or book multiple days?", "Yes. Add the stops, dates and pickup times you have in mind so we can quote for the full trip."),
    ("Which vehicle should I choose?", "The Honda Shuttle and Toyota Prius take up to four passengers. The Toyota KDH and Nissan Van take up to eight. Tell us about your luggage so we can confirm what fits."),
    ("When is my ride confirmed?", "Your ride is confirmed once we’ve agreed on the route, price and availability with you on WhatsApp."),
)


def sections(base, icon, button, config):
    airport = quote("Bandaranaike International Airport (CMB)")
    contact = base + "en/contact/"
    whatsapp = "https://wa.me/" + config["whatsapp"]
    reviews_url = config.get("google_reviews_url")
    search_query = quote(config["name"] + " " + config["address"])
    google_url = reviews_url or f"https://www.google.com/maps/search/?api=1&amp;query={search_query}"
    google_label = "Read Google reviews" if reviews_url else "Find Serenda on Google Maps"
    vehicles = "".join(
        f'<li>{icon("car")}<div><h3>{escape(name)}</h3><span>Up to {capacity} passengers</span></div></li>'
        for name, capacity in config["vehicles"].items()
    )
    faq = "".join(f'<details><summary>{question}</summary><p>{answer}</p></details>' for question, answer in QUESTIONS)
    email = escape(config["email"])
    tel = escape(config["phone"])
    return f'''
    <section class="cinema-services" id="services">
      <div class="wrap cinema-service-grid" data-cinema-reveal>
        <div><p class="cinema-kicker">Private transportation</p><h2>Land.<br><em>Then go.</em></h2>
        <p>Airport pickups, hotel transfers and multi-day rides across Sri Lanka.</p></div>
        <div class="cinema-route-links">
          <a href="{contact}?pickup={airport}#quote"><span>Airport transfers<small>From arrivals to your hotel</small></span>{icon("arrow")}</a>
          <a href="{contact}#quote"><span>City and hotel transfers<small>From one address to the next</small></span>{icon("arrow")}</a>
          <a href="{contact}#quote"><span>Multi-day transport<small>Send us your route and planned stops</small></span>{icon("arrow")}</a>
        </div>
      </div>
    </section>
    <section class="home-why" id="why-serenda">
      <div class="wrap home-why-grid">
        <img src="{base}assets/images/destinations/sigiriya-film.webp" alt="Sigiriya rising above the forest" width="1280" height="720" loading="lazy">
        <div data-cinema-reveal><h2 class="home-heading">Why choose <em>Serenda?</em></h2>
          <ul class="home-benefits">
            <li>{icon("car")}<div><strong>Just your group</strong><p>A private vehicle for you and your travel companions.</p></div></li>
            <li>{icon("compass")}<div><strong>Islandwide pickups</strong><p>Start at an airport, a hotel or a pickup point you share.</p></div></li>
            <li>{icon("route")}<div><strong>A route that fits your plans</strong><p>Tell us your stops, timings and how many days you need.</p></div></li>
          </ul>
        </div>
      </div>
    </section>
    <section class="home-fleet" id="vehicles">
      <div class="wrap" data-cinema-reveal><h2 class="home-heading">Room for <em>your group.</em></h2>
        <ul class="home-vehicles">{vehicles}</ul>
        <p>Share your luggage details when you ask for a quote. We’ll check availability and fit.</p>
      </div>
    </section>
    <section class="home-faq" id="faq">
      <div class="wrap home-faq-grid" data-cinema-reveal>
        <div><p class="cinema-kicker">Frequently asked questions</p><h2 class="home-heading">Good to <em>know.</em></h2><p>Have another question?</p>
        <a class="text-link" href="{whatsapp}">Ask us on WhatsApp {icon("chat")}</a></div>
        <div class="home-questions">{faq}</div>
      </div>
    </section>
    <section class="home-reviews" id="reviews">
      <div class="wrap home-reviews-inner" data-cinema-reveal>
        <div><p class="cinema-kicker">Google reviews</p><h2 class="home-heading">Travelled with us?</h2>
        <p>Share your experience on Google if you’ve taken a ride with Serenda.</p></div>
        {button(escape(google_url) if reviews_url else google_url, google_label, symbol="arrow")}
      </div>
    </section>
    <section class="cinema-end" id="contact">
      <div class="wrap" data-cinema-reveal><h2>Where to next?</h2>{button(contact+"#quote", "Get a quote")}
        <address class="home-contact"><a href="{whatsapp}">{tel} · WhatsApp</a>
        <a href="mailto:{email}">{email}</a><span>{escape(config["address"])}</span></address>
      </div>
    </section>'''

"""Media-led English homepage and Ella route preview."""
from html import escape
from urllib.parse import quote
from home_content import sections

PLACES = ("Bandaranaike International Airport (CMB)", "Colombo", "Negombo", "Galle", "Mirissa", "Ella", "Kandy", "Sigiriya", "Bentota", "Unawatuna", "Yala", "Matara", "Weligama", "Dambulla", "Nuwara Eliya", "Tissamaharama")
FILMS = (
    ("mirissa", "Mirissa", "South coast", "Palms, surf and long afternoons.", "hero/mirissa-coast"),
    ("ella", "Ella", "Hill country", "Tea hills and the Nine Arches Bridge.", "destinations/ella-film"),
    ("sigiriya", "Sigiriya", "Cultural Triangle", "An ancient fortress above the forest.", "destinations/sigiriya-film"),
    ("galle", "Galle", "South coast", "Fort walls meet the Indian Ocean.", "destinations/galle-film"),
)


def film(base, stem, eager=False, auto=False):
    path = f"{base}assets/images/{stem}"
    priority = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return f'''<div class="film-media" aria-hidden="true">
    <img src="{path}.webp" alt="" {priority} width="1280" height="720">
    <video muted loop playsinline preload="none" data-film-src="{path}.mp4" {"data-film-auto" if auto else ""}></video>
    </div>'''


def places():
    rows = [f'<option value="{escape(name)}"></option>' for name in PLACES]
    rows[0] = f'<option value="{escape(PLACES[0])}" label="Colombo Airport, Katunayake, CMB"></option>'
    return '<datalist id="places">' + "".join(rows) + '</datalist>'


def route_bar(base, icon):
    return f'''<form class="route-bar" action="{base}en/contact/#quote" method="get" aria-label="Start a quote">
    <label>{icon("pin")}<span>Pickup</span><input name="pickup" list="places" placeholder="Airport or hotel" required maxlength="150"></label>
    <label>{icon("route")}<span>Destination</span><input name="destination" list="places" placeholder="Town or hotel" required maxlength="150"></label>
    <label>{icon("calendar")}<span>Pickup date</span><input name="date" type="date" required></label>
    <button class="button" type="submit">Get a quote {icon("arrow")}</button>
    </form>{places()}'''


def toggle(icon, autoplay=False):
    name = "Pause video" if autoplay else "Play video"
    return f'<button class="film-toggle round" type="button" aria-label="{name}" title="{name}" data-film-toggle hidden>{icon("pause" if autoplay else "play")}</button>'


SOUNDS = {"mirissa": "Sea breeze", "ella": "Passing train", "sigiriya": "Highland wind", "galle": "Waves and gulls"}


def audio_controls(base, slug, icon):
    return f'''<button class="film-sound round" type="button" data-sound-toggle aria-pressed="false"
    aria-label="Play ambience: {SOUNDS[slug]}" title="Play ambience: {SOUNDS[slug]}" hidden>{icon("sound-off")}</button>
    <audio loop preload="none" data-sound-src="{base}assets/audio/{slug}.mp3" data-sound-name="{SOUNDS[slug]}"></audio>'''


def home(base, icon, button, config):
    tabs = "".join(f'''<button type="button" data-film-choice data-name="{name}" data-region="{region}" data-copy="{copy}" data-poster="{base}assets/images/{stem}.webp" data-src="{base}assets/images/{stem}.mp4" data-href="{base}en/destinations/{slug}/" data-audio="{base}assets/audio/{slug}.mp3" data-sound="{SOUNDS[slug]}" aria-pressed="{str(i == 0).lower()}"><span>0{i+1}</span>{name}</button>''' for i, (slug, name, region, copy, stem) in enumerate(FILMS))
    return f'''
    <section class="cinema-hero cinema-image" data-film-group>
      {film(base, FILMS[0][4], eager=True, auto=True)}
      <div class="wrap cinema-hero-inner">
        <div class="cinema-hero-copy"><p class="cinema-kicker">Sri Lanka · Private transfers</p>
        <h1>Sri Lanka.<br><em>Your pace.</em></h1>
        <p class="cinema-intro">From airport arrivals to island roads. We’ll drive.</p></div>
        <div class="hero-extra"><a href="#destination-films">Explore the island {icon("down")}</a>{toggle(icon, True)}{audio_controls(base, "mirissa", icon)}</div>
        {route_bar(base, icon)}
      </div>
    </section>
    <section class="cinema-destinations" id="destination-films">
      <div class="wrap cinema-heading" data-cinema-reveal><div><p class="cinema-kicker">Destinations</p><h2>Pick a place.</h2></div><a class="text-link" href="{base}en/destinations/">All destinations {icon("arrow")}</a></div>
      <div class="wrap">
        <div class="film-tabs" role="group" aria-label="Choose a destination">{tabs}</div>
        <div class="destination-film cinema-image" data-film-group>
          <div class="film-parallax">{film(base, FILMS[0][4], auto=True)}</div>
          <div class="film-caption" aria-live="polite"><p class="cinema-kicker" data-film-region>South coast</p>
          <h3 data-film-name>Mirissa</h3><p data-film-copy>Palms, surf and long afternoons.</p>
          <a class="text-link" data-film-link href="{base}en/destinations/mirissa/">View destination {icon("arrow")}</a></div>
          <div class="film-actions">{toggle(icon)}{audio_controls(base, "mirissa", icon)}</div>
        </div>
      </div>
    </section>
    {sections(base, icon, button, config)}'''


def ella(base, icon, button):
    pickup = quote(PLACES[0])
    return f'''
    <section class="cinema-hero cinema-image cinema-ella" data-film-group>
      {film(base, FILMS[1][4], eager=True, auto=True)}
      <div class="wrap cinema-hero-inner">
        <div class="cinema-hero-copy">
          <a class="cinema-kicker cinema-back" href="{base}en/destinations/">{icon("left")} Destinations</a>
          <h1>To <em>Ella.</em></h1>
          <p class="cinema-intro">Private transfers to Sri Lanka’s hill country.</p>
          {button(base+"en/contact/?destination=Ella#quote", "Get an Ella quote")}
        </div>
        <div class="hero-extra"><a href="#ella-routes">Plan your transfer {icon("down")}</a>{toggle(icon, True)}{audio_controls(base, "ella", icon)}</div>
      </div>
    </section>
    <section class="cinema-services ella-routes" id="ella-routes">
      <div class="wrap cinema-service-grid" data-cinema-reveal>
        <div><p class="cinema-kicker">Transfers to Ella</p><h2>Meet you<br><em>in the hills.</em></h2>
        <p>Arriving by train? Share your station and arrival time. For a hillside stay, send the hotel’s map pin.</p></div>
        <div class="cinema-route-links">
          <a href="{base}en/contact/?pickup={pickup}&amp;destination=Ella#quote"><span>Colombo Airport → Ella</span>{icon("arrow")}</a>
          <a href="{base}en/contact/?pickup=Kandy&amp;destination=Ella#quote"><span>Kandy → Ella</span>{icon("arrow")}</a>
          <a href="{base}en/contact/?pickup=Ella&amp;destination=Mirissa#quote"><span>Ella → Mirissa</span>{icon("arrow")}</a>
        </div>
      </div>
    </section>
    <section class="cinema-end cinema-end-ella">
      <div class="wrap" data-cinema-reveal><h2>Your ride to Ella.</h2>{button(base+"en/contact/?destination=Ella#quote", "Get a quote")}</div>
    </section>'''

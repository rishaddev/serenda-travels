# Serenda Travels

English static site with eight main pages and ten destination guides. The public build uses HTML, CSS and vanilla JavaScript. Python is only used to regenerate the files.

## Preview locally

Run `python3 build.py`, then `python3 -m http.server 3000 --directory public`. Open `http://localhost:3000/en/`.

## Deploy

1. In `config.json`, replace `https://example.com` with the final HTTPS origin. For a subdirectory deployment, set `base_path` to its path, such as `/transfers`. Leave it empty for a root deployment.
2. Run `python3 build.py` and upload the contents of `public/` to the web root or configured subdirectory.
3. Configure the host to serve `404.html` for missing URLs with HTTP status 404. Configure the site-wide `robots.txt` at the origin root if you deploy in a subdirectory.

The generated files can be served by conventional hosting or deployed as static output to Cloudflare Pages, Netlify or Vercel. The root entry redirects to `en/`; share that URL directly. The sitemap, canonical links and social previews use the configured production URL.

## Update content and media

- `config.json` contains business and vehicle details, deployment settings and social links. Empty social settings stay hidden.
- `content.py` contains services and the destination guides. `build.py` contains shared templates and page content.
- Keep site media and static assets in `public/assets/`. The build regenerates the pages in `public/` and serves these assets directly; there is no separate root-level assets folder.
- An existing `public/en/index.html` is preserved by the build so custom homepage design is not overwritten. Remove that file only when you intentionally want to regenerate it from the Python templates.
- The English edition has one language. Before publishing another language, add translated pages and metadata and generate matching language alternates for each route.
- Add the original logo to `public/assets/images/logo/` and set the relative image path in `config.json`. The preview uses a text wordmark because the pasted logo was not available as a workspace file.
- The Experiences lightbox currently shows scenery. Add the original customer files and descriptive alt text after obtaining permission to publish. Add fleet photography when you have pictures of the actual vehicles or authorized partner vehicles.
- To change the hero, replace `public/assets/images/hero/mirissa-coast.mp4` and `mirissa-coast.webp`. Keep the video muted and compressed, update the dimensions if they change and record the new source and license.
- WhatsApp opens an encoded draft for the customer to review and send. The site does not store enquiries. A draft does not confirm a booking.

## Media credits

- Hero video and poster by [Eslam Mohammed Abdelmaksoud on Pexels](https://www.pexels.com/video/stunning-aerial-view-of-mirissa-sri-lanka-coastline-32504493/), used under the [Pexels License](https://www.pexels.com/license/).
- Mirissa by [Zoshua Colah on Unsplash](https://unsplash.com/photos/coconut-palm-trees-on-mirissa-headland-YWIl6_0QPkI).
- [Ella on Unsplash](https://unsplash.com/photos/a-train-traveling-over-a-bridge-in-the-middle-of-a-forest-gE1qG4s8DKY).
- Sigiriya by [Dylan Shaw on Unsplash](https://unsplash.com/photos/brown-rock-formation-on-green-grass-field-during-daytime-smUAKwMT8XA).
- [Galle on Unsplash](https://unsplash.com/photos/lighthouse-and-ocean-view-at-sri-lankas-coastline-gdM8BZYHXdI).
- Destination photos are used under the [Unsplash License](https://unsplash.com/license/). Font licenses ship with the local font files.

## Cinematic preview

The homepage and Ella destination page use the new cinematic layout. The quote form suggests common Sri Lankan locations and accepts any typed address.

Additional clips and their stills use the [Pexels License](https://www.pexels.com/license/). Footage sources are [Ella and the Nine Arches Bridge](https://www.pexels.com/video/drone-view-of-train-on-nine-arches-bridge-sri-lanka-32629871/), [Sigiriya Rock](https://www.pexels.com/video/stunning-aerial-view-of-sigiriya-rock-sri-lanka-34100385/) and [Galle Fort](https://www.pexels.com/video/aerial-view-of-galle-fort-in-sri-lanka-32614245/).

## Homepage navigation, reviews and audio

The primary navigation links to the homepage chapters. The original service, vehicle, contact and destination URLs are still available.

Set `google_reviews_url` in `config.json` to the official Serenda Travels Google Business review link. Until a profile URL is supplied, the homepage links to a Google Maps search for the business name and address.

The four optional ambience tracks in `public/assets/audio/` are original sound designs created for the site. They only load after a visitor enables sound and are separate from the destination footage.

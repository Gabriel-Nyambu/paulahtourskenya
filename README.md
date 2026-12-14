# African Nature Trek Safaris: website

Static, multi-page safari website for African Nature Trek Safaris, covering Kenya, Tanzania, Rwanda and Uganda. Plain HTML, CSS and JavaScript: no framework, no build step needed to host it. Look: cream backgrounds, deep forest green `#1f3326` and olive/khaki `#c9c48f`, with Noto Serif TC headings, Jost body text, Italianno script accents and Anaheim labels.

## Placeholders to replace before launch
The business details are not confirmed yet. They live at the top of `tools/build.py`, between `# >>> PLACEHOLDERS` and `# <<< PLACEHOLDERS`:
- `SITE`: the domain (currently `https://www.africannaturetreksafaris.com/`, a placeholder)
- `PHONE`, `PHONE_RAW`, `WA`: phone and WhatsApp (currently `+254 700 000 000`)
- `EMAIL`: currently `info@africannaturetreksafaris.com`
- `BASE`: the office town (currently just `Kenya`)
- `SOCIAL`: Facebook / Instagram links (empty, so none are shown)
- `NEWS`: mailing-list link (empty, so the link is hidden)

Change them, then run `python tools/build.py` to regenerate every page, the sitemap, robots.txt, the structured data and the enquiry form settings in `js/main.js`. Search the HTML for `700 000 000` to confirm nothing old is left.

## Pages (content flow follows Fine D-Tails)
- `index.html` home: hero and itinerary finder, trust figures, destinations, experiences, featured itineraries, wildlife, when to go, services, a note from the team, why us, FAQ, CTA
- `kenya.html`, `tanzania.html`, `uganda.html`, `rwanda.html`: overview, parks, when to go, accommodation, practical information, FAQ, itineraries, other countries, CTA
- `experiences.html`: experience categories, featured experience (gorilla trekking), why us, CTA
- `itineraries.html`: 10 itineraries with Destination, Style and Duration filters (`itineraries.html#uganda`, `#family` etc. preselect)
- 10 itinerary pages: route and highlight tags, day-by-day by stop, what's included, trip summary (duration, style, countries, price from), parks on the route, related itineraries
- `when-to-go.html`, `about.html`, `contact.html` (enquiry form), `credits.html`, `404.html`

Itinerary prices are guide prices per person sharing, researched from 2026 park and permit fees and the named camps' rates. Confirm them before launch.

## SEO built in
- Unique `<title>`, meta description, canonical, Open Graph and Twitter tags on every page
- JSON-LD: TravelAgency (with address, hours, phone), WebSite, BreadcrumbList, TouristDestination, TouristTrip with AggregateOffer prices, ItemList and FAQPage
- One `<h1>` per page, semantic sections, descriptive alt text, lazy-loaded WebP images with the hero preloaded
- `sitemap.xml` and `robots.txt`; keyword-rich file names (e.g. `classic-kenya-safari.html`)

## Edit content
All text, prices and itineraries live in `tools/build.py`. Change them there, then run `python tools/build.py` to regenerate every page, the sitemap and the structured data together. You can also edit the HTML directly.

## Before going live
1. Replace the stock photos with your own guest/guide photos where possible (current ones are CC BY 2.0, credited in `credits.html` and `IMAGE-CREDITS.md`).
2. Add the logo file and swap it into the header (`.logo` in `tools/build.py`).
3. Confirm itinerary prices and camps.
4. Add real guest reviews (Google or TripAdvisor) once you have them. None are shown yet.
5. The enquiry form prepares a WhatsApp or email message. For direct submissions on Netlify, add `data-netlify="true" name="enquiry"` to the form and remove the submit handler in `js/main.js`.

## Version 4 (Go2Africa-style depth and motion)
- 18 park guide pages (why go, month bar, season table, where to stay, getting there, itineraries, FAQs) plus `park-guides.html`.
- Itinerary pages: overview, highlights, route at a glance, an "At a glance" box, full day-by-day (travel, meals, overnight lodge), included / not included / good to know, and FAQs.
- Guides: `when-to-go.html` (travel by month tabs, migration calendar), `safari-cost.html`, `safari-guide.html` (Safari 101).
- Country pages: five "why go" reasons and an in-page section menu.
- Motion: scroll reveals, hero zoom, count-up stats, ticker, live "right now" month panel, animated day timeline, parallax, scroll progress bar, back-to-top. All of it switches off for visitors who prefer reduced motion.
- Every internal link, anchor and sitemap entry is checked after each build: 43 pages, no broken links and no orphan pages.

## Version 8 and 9
- Itineraries run by road wherever that is realistic. Serengeti to Maasai Mara crosses at Sirari–Isebania into the Mara Triangle. Flights stay only on the fly-in honeymoon trip and the Arusha to Zanzibar hop.
- Every night has a named camp or lodge, and every day has a fuller description.
- Renamed to African Nature Trek Safaris, with contact details as placeholders (see above).

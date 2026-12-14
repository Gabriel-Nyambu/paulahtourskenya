# Paulah Tours Kenya: website redesign

Static, multi-page safari website for Paulah Tours Kenya (www.paulahtourskenya.com). Plain HTML, CSS and JavaScript: no framework, no build step needed to host it. It follows the visual language of the Fine D-Tails project (Jost type, photo-led full-width bands, small tracked labels) in Paulah's own palette: earth brown `#2b1f18`, sand `#f5eee4` and red-earth `#b8502a`.

## Pages (content flow follows Fine D-Tails)
- `index.html` home: hero and itinerary finder, trust figures, destinations, experiences, featured itineraries, wildlife, when to go, services, reviews, why us, FAQ, CTA
- `kenya.html`, `tanzania.html`, `uganda.html`, `rwanda.html`: overview, parks, when to go, accommodation, practical information, FAQ, itineraries, other countries, CTA
- `experiences.html`: experience categories, featured experience (gorilla trekking), why us, CTA
- `itineraries.html`: 10 itineraries with Destination, Style and Duration filters (`itineraries.html#uganda`, `#family` etc. preselect)
- 10 itinerary pages: route and highlight tags, day-by-day by stop, what's included, trip summary (duration, style, countries, price from), parks on the route, related itineraries
- `when-to-go.html`, `about.html`, `contact.html` (enquiry form), `credits.html`, `404.html`

Itinerary prices are guide prices per person sharing, researched from 2026 park and permit fees and mid-range lodge rates. Paulah should confirm them before launch.

## SEO built in
- Unique `<title>`, meta description, canonical, Open Graph and Twitter tags on every page
- JSON-LD: TravelAgency (with address, hours, phone, socials), WebSite, BreadcrumbList, TouristDestination, TouristTrip with AggregateOffer prices, ItemList and FAQPage
- One `<h1>` per page, semantic sections, descriptive alt text, lazy-loaded WebP images with the hero preloaded
- `sitemap.xml` and `robots.txt`; keyword-rich file names (e.g. `5-day-amboseli-tsavo-west-tsavo-east-safari.html`)

## Edit content
All text, prices and itineraries live in `tools/build.py`. Change them there, then run `python tools/build.py` to regenerate every page, the sitemap and the structured data together. You can also edit the HTML directly.

## Before going live
1. Replace the stock photos with Paulah's own guest/guide photos where possible (current ones are CC BY 2.0, credited in `credits.html` and `IMAGE-CREDITS.md`).
2. Add the Paulah logo file and swap it into the header (`.logo` in `tools/build.py`).
3. Confirm itinerary prices and lodges with Paulah. The old package pages are retired.
4. Paste the exact text of guest reviews (Carola, Anette, Holger, Brian) or connect Google/TripAdvisor reviews.
5. The enquiry form prepares a WhatsApp or email message. For direct submissions on Netlify, add `data-netlify="true" name="enquiry"` to the form and remove the submit handler in `js/main.js`.
6. Old URLs (`package.html` to `package5.html`) should 301-redirect to the new itinerary pages, e.g. in `.htaccess` or `netlify.toml`.

## Version 4 (Go2Africa-style depth and motion)
- 18 park guide pages (why go, month bar, season table, where to stay, getting there, itineraries, FAQs) plus `park-guides.html`.
- Itinerary pages: overview, highlights, route at a glance, an "At a glance" box, full day-by-day (travel, meals, overnight lodge), included / not included / good to know, and FAQs.
- Guides: `when-to-go.html` (travel by month tabs, migration calendar), `safari-cost.html`, `safari-guide.html` (Safari 101).
- Country pages: five "why go" reasons and an in-page section menu.
- Motion: scroll reveals, hero zoom, count-up stats, ticker, live "right now" month panel, animated day timeline, parallax, scroll progress bar, back-to-top. All of it switches off for visitors who prefer reduced motion.
- Every internal link, anchor and sitemap entry is checked after each build: 43 pages, no broken links and no orphan pages.

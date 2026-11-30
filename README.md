# D Dynamic Fitness: website

A static site for Coach Don Michael Ondiro (@d_dynamicfitness_), personal trainer in Nairobi. It follows the ProfResults local SEO playbook.

## Edit, then rebuild
1. Open `build.py` and fill in every `PLACEHOLDER` in `BUSINESS`: phone, email, domain, hours, Facebook URL, and street address (if there is a gym). These values must match the Google Business Profile exactly.
2. Swap `map_embed` for the GBP's own embed URL once the profile exists.
3. Confirm the services and areas with the client before launch. Copy lives in:
   - `content.py`: original services, areas, FAQs, images
   - `content_extra.py`: long-form sections for the original services and areas
   - `content_more.py`: the newer categories, the video library, which videos appear on which page, and category order
   - `CATEGORY_IMG` in `content.py`: the main photo for each category
4. Run `python build.py`. All pages, the schema, `sitemap.xml` (with video entries) and `robots.txt` are regenerated.

## Site map (27 pages + 404)
- Home, About, Book, Videos, Gallery, FAQ, Contact
- 12 training categories under `/services/`:
  - Personal Training, Fitness & Weight Training, MMA, Aerobics & Cardio
  - Jeet Kune Do, Boxing & Kickboxing, Calisthenics, Weight Loss
  - Strength & Conditioning, Group & Partner, Kids & Teens, Mobility
- 6 area pages under `/areas/`: Westlands, Kilimani, Kileleshwa, Lavington, Karen, Parklands

## Brand
- `assets/logo-mark.png` (512px), `logo-mark-160.png`, `favicon.png`, `apple-touch-icon.png`: the circular D emblem cut from the client's logo.
- `assets/logo-full.jpg`: the full D-Dynamic Fitness logo. `assets/og-image.jpg`: 1200x630 social share card.

## Media
All photos and videos are Coach Don's own footage from the green turf gym (client Drive folder "Don", November 2026). The rooftop photo shoots and the splits videos from that folder are not used.
- `/videos/`: 7 videos re-encoded to 720p H.264, each with a poster: full body, back day and leg day kettlebell sessions, athletic legs, push-up challenge, tricep challenge, martial arts compilation. Plus `hero-loop.mp4`, `hero-loop-vertical.mp4` and `hero-poster.jpg`.
- `/images/`: 22 stills (900x1200) taken from those videos, cropped above the burned-in subtitles.
- `VIDEO_FOR` in `content_more.py` decides which videos appear on each category page, `VIDEO_CATEGORY` decides where each sits on the Videos page. Kids & Teens and Mobility use photos only.
- Players use `preload="none"`, so a video only downloads when someone presses play. Every video has VideoObject schema and a video sitemap entry.

## Booking form
`booking_form()` in `build.py` renders the form on `book.html`, the home page, Contact, and every training and area page (with that training or area preselected). It collects name, phone, training, area, session type, level, date, time and goal, then `assets/main.js` opens WhatsApp to the business number with the booking filled in. No backend needed.

## On-page SEO (from the playbook)
- **Titles:** BEST + category + city + services + near me. **H1:** category + city. **H2s:** services.
- **NAP:** in every footer, plus a NAP card and an embedded map on Home and Contact.
- **Schema (JSON-LD):**
  - LocalBusiness with areaServed, an OfferCatalog and the founder as a Person
  - WebSite, Service, BreadcrumbList and FAQPage
  - VideoObject, ImageGallery, AboutPage and ContactPage
- **Interlinking:** service pages link to areas and area pages link to services. Home and Contact link to all areas and the main services.

## Not included on purpose
- No reviews or ratings. There are none to cite yet, so nothing was invented.
- Main article copy is about 420–960 words per service page and about 500–550 per area page, plus the FAQs. The playbook's advanced target is 1,000–2,000 for services and 1,200–2,200 for areas. Add more if the site can't reach the top 3.

## Validate after deploy
- https://validator.schema.org/
- Google Search Console: submit `/sitemap.xml`

## Live preview (GitHub Pages)
- Repo: https://github.com/alvin659/d-dynamic-fitness
- Live: https://alvin659.github.io/d-dynamic-fitness/
- To update it after editing, rebuild for the Pages address, then push:
  ```
  MSYS_NO_PATHCONV=1 SITE_URL=https://alvin659.github.io/d-dynamic-fitness BASE_PATH=/d-dynamic-fitness/ python build.py
  git add -A && git commit -m "Update site" && git push
  ```
- When the real domain is ready, set `site_url` in `build.py`, run `python build.py` without the overrides, and point the domain at the host.

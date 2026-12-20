# Getting Layola to rank for "coaching institute near me / in Godavarikhani"

The website now has the on-page SEO/GEO foundation. Ranking #1 for "near me" searches mostly depends on the steps below, which cannot be done from the code.

## 1. Cloudflare Pages

The live website is https://layola-coaching-centre.pages.dev/ and uses direct uploads. GitHub pushes do not deploy automatically.

To change shared layouts and copy, edit `tools/render.py` and `tools/copy.json`. The renderer replaces the page bodies, preserving SEO metadata from the existing page heads. Run from the project root to rebuild, validate and publish.

```sh
output=$(mktemp -d) && python3 tools/render.py &&
python3 tools/build-pages.py "$output/public" &&
python3 tools/check-pages.py "$output/public" &&
npx wrangler@4 pages deploy "$output/public" --project-name layola-coaching-centre --branch main
```

1. Verify the site in Google Search Console and submit https://layola-coaching-centre.pages.dev/sitemap.xml.
2. Import the verified site into Bing Webmaster Tools.

## 2. Google Business Profile (the #1 factor for "near me")
- Create or claim "Layola Coaching Centre" at business.google.com. Verify it by postcard or phone.
- Category: "Coaching center" (add "Tutoring service", "Educational institution" as secondary).
- Name, Address and Phone must match the website exactly:
  Layola Coaching Centre, Markandeya Colony, Beside Andhra Bank, Ramagundam, Telangana 505209, +91 98497 40548.
- Add the website URL, opening hours, all courses as services, and 10+ real photos.
- Ask every current and past student or parent for a Google review. Reviews and recency are the biggest ranking lever. Reply to each one.
- Post an update at least monthly (results, new batches, admissions open).

## 3. Citations (what ChatGPT, Perplexity and Google AI quote)
List the same Name/Address/Phone on: Justdial, Sulekha, IndiaMART, Facebook page, Instagram, YouTube, LinkedIn, Yellow Pages India, Bing Places, Apple Business Connect. Link the website from each.
Once you have these profile URLs, add them as `sameAs` in the home page JSON-LD.

## 4. Content only you can provide (the site will not invent it)
- Fees or fee ranges, batch timings, batch sizes, class hours
- Faculty names and qualifications
- Recent results with names, ranks and years (parent consent for names and photos)
- Student and parent testimonials
Add these to the site and send them to me; each one improves ranking.

## 5. Spelling
People may search "Loyola" as well as "Layola". Consider using both naturally in the About page text ("also searched as Loyola").

## What was implemented in the code
- The homepage includes directions, opening hours, a course finder and nine FAQ answers in both languages.
- Structured data: EducationalOrganization + LocalBusiness (address, geo, phone, founding year, courses), FAQPage, Course and BreadcrumbList.
- Canonical, hreflang (en/te/x-default), Open Graph and Twitter tags, favicon set, 1200x630 social image.
- Real Telugu pages under `/te/` (pre-rendered, with Telugu titles and descriptions) so Telugu searches can index.
- `sitemap.xml`, `robots.txt` (with sitemap line) and `llms.txt` (a plain-text fact sheet for AI engines).

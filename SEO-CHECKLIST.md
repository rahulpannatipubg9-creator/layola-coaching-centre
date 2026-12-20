# Getting Layola to rank for "coaching institute near me / in Godavarikhani"

The website now has the on-page SEO/GEO foundation. Ranking #1 for "near me" searches mostly depends on the steps below, which cannot be done from the code.

## 1. After deploying to Vercel (do this first)
1. Replace the placeholder domain with your real one:
   `tools/set-domain.sh https://your-site.vercel.app`
   then redeploy. Until then canonicals, sitemap and social previews point to `YOUR-DOMAIN.vercel.app`.
2. A custom domain (e.g. layolacoaching.in, about ₹700/year) ranks and is trusted better than `*.vercel.app`. Add it in Vercel, then run the script again with that domain.
3. Google Search Console: add the site, submit `/sitemap.xml`, use "URL inspection" on the home page and "Request indexing".
4. Bing Webmaster Tools: import from Search Console. ChatGPT search uses Bing's index, so this matters for ChatGPT.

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
- Opening hours, so we can add `openingHoursSpecification` to the schema
Add these to the site and send them to me; each one improves ranking.

## 5. Spelling
People may search "Loyola" as well as "Layola". Consider using both naturally in the About page text ("also searched as Loyola").

## What was implemented in the code
- Home H1 and title now target "Coaching Institute in Godavarikhani"; a "Find us" block and 7-question FAQ were added.
- Structured data: EducationalOrganization + LocalBusiness (address, geo, phone, founding year, courses), FAQPage, Course and BreadcrumbList.
- Canonical, hreflang (en/te/x-default), Open Graph and Twitter tags, favicon set, 1200x630 social image.
- Real Telugu pages under `/te/` (pre-rendered, with Telugu titles and descriptions) so Telugu searches can index.
- `sitemap.xml`, `robots.txt` (with sitemap line) and `llms.txt` (a plain-text fact sheet for AI engines).

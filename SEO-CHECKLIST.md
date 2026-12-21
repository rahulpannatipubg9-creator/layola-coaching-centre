# Layola local search checklist

The public origin is [Layola Coaching Centre](https://layola-coaching-centre.pages.dev/). Keep its existing paths and the English and Telugu language links.

## Publish a content change

Use `tools/copy.json` for text, `tools/centre.json` for the shared business record and `tools/render.py` for templates. The renderer preserves the existing page titles, description tags, language links and Google ownership tag. Keep the Google verification meta tag on the public English homepage. Update sitemap dates only for pages that actually changed. The bilingual error template lives in `tools/404.html` and stays out of the sitemap.

```sh
output=$(mktemp -d) && python3 tools/render.py &&
python3 tools/build-pages.py "$output/public" &&
python3 tools/check-pages.py "$output/public" &&
npx wrangler@4 pages deploy "$output/public" --project-name layola-coaching-centre --branch main
```

Cloudflare Pages uses direct uploads. A GitHub push alone does not publish the site. Check that the homepage, course pages and Telugu paths return 200, a nonexistent URL returns 404, and no intended page has a noindex response header.

## Google Search and Maps

- Use [Search Console](https://search.google.com/search-console?resource_id=https%3A%2F%2Flayola-coaching-centre.pages.dev%2F) to check the [sitemap](https://layola-coaching-centre.pages.dev/sitemap.xml), indexed pages and URL inspections. Check the canonical URL and live result before requesting a recrawl of an important changed page. Submission does not guarantee indexing.
- Use [the existing listing](https://www.google.com/maps/search/?api=1&query=Layola+Coaching+Centre+Markandeya+Colony+Ramagundam+Telangana+505209). Avoid creating a duplicate. Verify the primary category, website, contact number, location, holiday hours and courses in the owner account. Centre hours and individual class schedules are different.
- Ask students and parents who have used Layola for honest feedback without incentives or rating requirements. Use the official review link or QR code from the profile when available. Reply without sharing student details. Use only photos and results cleared for publication.
- Compare 28-day periods in Search Console for local queries in both languages, including Godavarikhani and Ramagundam searches and individual courses. Separately track calls, direction requests and website visits in the Business Profile when available.

## ChatGPT Search

The [public robots file](https://layola-coaching-centre.pages.dev/robots.txt) allows search crawlers. Check Cloudflare security events for actual blocking before changing protections. A request that only copies a crawler name cannot prove the real crawler visited. See [OpenAI crawler documentation](https://developers.openai.com/api/docs/bots).

Keep course details, phone, location, directions and opening hours visible in the HTML. Update the optional llms.txt summary with factual changes. Keep school claims consistent between languages. Record referrals from ChatGPT where available and check source links for relevant queries. Search placement varies by time and location.

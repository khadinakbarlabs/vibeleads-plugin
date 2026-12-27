# Web and technology source guide

Purpose, required input and care points for each Actor, checked 2026-12-27 against public metadata. Apply the [contact-use gate](../contact-use.md) and [source access gate](../access-safety.md) first, then read the live input and price with `apify actors info <exact-id> --input` before a run.

- **Contact and detail switches:** during discovery, set every switch that collects people, emails or phones to false, including those marked “on by default”. Turn one on only for named, qualified businesses under the contact-use gate. Plain detail, such as an event page or a full job text, may be used when the request needs it and the price allows it.
- **Leave alone** settings are not filled in by VibeLeads. Proxy settings stay at the Actor's default and are never changed to get past a refusal. Keys, webhooks and personal-data options stay empty or off. Set a fallback or address-guessing setting to off or none if it is on by default; if that is not possible, use another Actor.
- Check the actual output rows before mapping them. Summary and error rows are not leads.

## Contents

- [scrape-google-serp](#scrape-google-serp)
- [bing-search-scraper](#bing-search-scraper)
- [website-stack-evidence-audit](#website-stack-evidence-audit)
- [website-seo-spider](#website-seo-spider)
- [website-backlink-checker](#website-backlink-checker)
- [backlink-opportunity-finder](#backlink-opportunity-finder)

## scrape-google-serp

`khadinakbar/scrape-google-serp` · [Store page](https://apify.com/khadinakbar/scrape-google-serp)

Read Google search results by keyword: destination links, People Also Ask, related searches, answer box, and where chosen domains rank.

- Required input: depends on the mode; check the live input.

## bing-search-scraper

`khadinakbar/bing-search-scraper` · [Store page](https://apify.com/khadinakbar/bing-search-scraper)

Read Bing organic results for a keyword or bing.com link: rank, title, link, snippet and date, by country and language.

- Required input: `queries`.
- Leave alone: `fallbackMode`, `proxyConfiguration`.

## website-stack-evidence-audit

`khadinakbar/website-stack-evidence-audit` · [Store page](https://apify.com/khadinakbar/website-stack-evidence-audit)

Audit website technology stacks from public page evidence. Export detected tools, categories, confidence, source routes, and timestamps per domain. An optional catalog tier adds broader technology coverage.

- Required input: `startUrls`.
- Leave alone: `useApifyProxy` (on by default).

## website-seo-spider

`khadinakbar/website-seo-spider` · [Store page](https://apify.com/khadinakbar/website-seo-spider)

Crawl public website pages into rows: titles, meta descriptions, headings, canonicals, links, status codes and redirects. Up to 5,000 pages per run.

- Required input: depends on the mode; check the live input.

## website-backlink-checker

`khadinakbar/website-backlink-checker` · [Store page](https://apify.com/khadinakbar/website-backlink-checker)

Extract backlinks pointing to any website, for up to 1,000 sites per run. Export linking pages, linking sites, anchor text, spam scores, a disavow file and an HTML report.

- Required input: `targets`.

## backlink-opportunity-finder

`khadinakbar/backlink-opportunity-finder` · [Store page](https://apify.com/khadinakbar/backlink-opportunity-finder)

Find relevant public pages for resource links, guest posts, list mentions, directories, podcasts and expert roundups. Returns scored prospect URLs from live Google organic results, ready for your own outreach.

- Required input: `keywords`.

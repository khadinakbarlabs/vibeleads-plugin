# News and funding research source guide

Purpose, required input and care points for each Actor, checked 2026-12-27 against public metadata. Apply the [contact-use gate](../contact-use.md) and [source access gate](../access-safety.md) first, then read the live input and price with `apify actors info <exact-id> --input` before a run.

- **Contact and detail switches:** during discovery, set every switch that collects people, emails or phones to false, including those marked “on by default”. Turn one on only for named, qualified businesses under the contact-use gate. Plain detail, such as an event page or a full job text, may be used when the request needs it and the price allows it.
- **Leave alone** settings are not filled in by VibeLeads. Proxy settings stay at the Actor's default and are never changed to get past a refusal. Keys, webhooks and personal-data options stay empty or off. Set a fallback or address-guessing setting to off or none if it is on by default; if that is not possible, use another Actor.
- Check the actual output rows before mapping them. Summary and error rows are not leads.

## Contents

- [google-news-scraper](#google-news-scraper)
- [reuters-news-scraper](#reuters-news-scraper)
- [financial-times-news-scraper](#financial-times-news-scraper)
- [bloomberg-news-scraper](#bloomberg-news-scraper)
- [sec-edgar-all-in-one-scraper](#sec-edgar-all-in-one-scraper)

## google-news-scraper

`khadinakbar/google-news-scraper` · [Store page](https://apify.com/khadinakbar/google-news-scraper)

Extract Google News articles by keyword, topic or region, with title, publisher, real article URL, publish date and optional full text.

- Required input: depends on the mode; check the live input.

## reuters-news-scraper

`khadinakbar/reuters-news-scraper` · [Store page](https://apify.com/khadinakbar/reuters-news-scraper)

Scrape Reuters headlines, publish times, sections, images and tags from the public news sitemap and Bing News site:reuters.com search. Returns article metadata only.

- Required input: depends on the mode; check the live input.
- Leave alone: `proxyConfiguration`.

## financial-times-news-scraper

`khadinakbar/financial-times-news-scraper` · [Store page](https://apify.com/khadinakbar/financial-times-news-scraper)

Financial Times news scraper for FT headlines, teasers, pictures and links. Search words, date ranges, watch lists and only-new monitoring. See which FT desks and journalists shared each story, plus reader reactions.

- Required input: depends on the mode; check the live input.

## bloomberg-news-scraper

`khadinakbar/bloomberg-news-scraper` · [Store page](https://apify.com/khadinakbar/bloomberg-news-scraper)

Scrape Bloomberg news headlines, summaries, authors, tickers and images from Bloomberg's public section feeds. Filter by keyword, ticker or date.

- Required input: depends on the mode; check the live input.

## sec-edgar-all-in-one-scraper

`khadinakbar/sec-edgar-all-in-one-scraper` · [Store page](https://apify.com/khadinakbar/sec-edgar-all-in-one-scraper)

Get SEC EDGAR filings as clean rows: 10-K, 10-Q, 8-K, insider trades with price and value, 13F holdings with change versus last quarter, 13D/13G stakes, Form D raises, XBRL facts and full-text search. Type a ticker, CIK, filing link or keyword.

- Required input: depends on the mode; check the live input.

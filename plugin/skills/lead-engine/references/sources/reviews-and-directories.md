# Reviews and directories source guide

Purpose, required input and care points for each Actor, checked 2026-12-27 against public metadata. Apply the [contact-use gate](../contact-use.md) and [source access gate](../access-safety.md) first, then read the live input and price with `apify actors info <exact-id> --input` before a run.

- **Contact and detail switches:** during discovery, set every switch that collects people, emails or phones to false, including those marked “on by default”. Turn one on only for named, qualified businesses under the contact-use gate. Plain detail, such as an event page or a full job text, may be used when the request needs it and the price allows it.
- **Leave alone** settings are not filled in by VibeLeads. Proxy settings stay at the Actor's default and are never changed to get past a refusal. Keys, webhooks and personal-data options stay empty or off. Set a fallback or address-guessing setting to off or none if it is on by default; if that is not possible, use another Actor.
- Check the actual output rows before mapping them. Summary and error rows are not leads.

## Contents

- [clutch-scraper](#clutch-scraper)
- [clutch-reviews-scraper](#clutch-reviews-scraper)
- [g2-product-reviews-scraper](#g2-product-reviews-scraper)
- [capterra-reviews-scraper](#capterra-reviews-scraper)
- [gartner-peer-insights-scraper](#gartner-peer-insights-scraper)
- [software-reviews-all-in-one-scraper](#software-reviews-all-in-one-scraper)
- [trustpilot-company-scraper](#trustpilot-company-scraper)
- [trustpilot-reviews-scraper](#trustpilot-reviews-scraper)
- [google-maps-reviews-scraper](#google-maps-reviews-scraper)
- [yelp-reviews-scraper](#yelp-reviews-scraper)
- [glassdoor-reviews-scraper](#glassdoor-reviews-scraper)

## clutch-scraper

`khadinakbar/clutch-scraper` · [Store page](https://apify.com/khadinakbar/clutch-scraper)

Scrape Clutch.co listing pages into B2B agency records: names, profiles, websites, ratings, review counts, hourly rates, project sizes, team sizes, locations, services, verified and sponsored flags. Supports multi-URL runs, filters and pagination.

- Required input: depends on the mode; check the live input.

## clutch-reviews-scraper

`khadinakbar/clutch-reviews-scraper` · [Store page](https://apify.com/khadinakbar/clutch-reviews-scraper)

Scrape client reviews from any Clutch.co agency profile, with overall, quality, schedule, cost and referral ratings, reviewer role, company size, industry, location, budget, services and full Q&A feedback.

- Required input: `profileUrls`.
- Contact and detail switches: `includeAgencyEmails`.

## g2-product-reviews-scraper

`khadinakbar/g2-product-reviews-scraper` · [Store page](https://apify.com/khadinakbar/g2-product-reviews-scraper)

Get G2 product reviews and details: star ratings, pros, cons, reviewer role and company size. Paste product URLs or search by name. Up to 20 public reviews per product.

- Required input: depends on the mode; check the live input.

## capterra-reviews-scraper

`khadinakbar/capterra-reviews-scraper` · [Store page](https://apify.com/khadinakbar/capterra-reviews-scraper)

Scrape Capterra software reviews and product metadata: star ratings, written reviews, pros, cons and reviewer firmographics. Paste a product URL or search by product name.

- Required input: depends on the mode; check the live input.
- Leave alone: `proxyConfiguration`.

## gartner-peer-insights-scraper

`khadinakbar/gartner-peer-insights-scraper` · [Store page](https://apify.com/khadinakbar/gartner-peer-insights-scraper)

Scrape public Gartner Peer Insights product profiles, ratings, market listings and review samples.

- Required input: depends on the mode; check the live input.
- Leave alone: `proxyConfiguration`.

## software-reviews-all-in-one-scraper

`khadinakbar/software-reviews-all-in-one-scraper` · [Store page](https://apify.com/khadinakbar/software-reviews-all-in-one-scraper)

Public B2B software reviews from G2, Capterra, TrustRadius and Software Advice in one format: 5-point rating, reviewer role and company size, pros and cons, source link.

- Required input: depends on the mode; check the live input.
- Leave alone: `proxyConfiguration`.

## trustpilot-company-scraper

`khadinakbar/trustpilot-company-scraper` · [Store page](https://apify.com/khadinakbar/trustpilot-company-scraper)

Scrape Trustpilot company profiles, search results and category leaderboards from domains, Trustpilot URLs, search terms or category URLs. Returns TrustScore, review count, claimed status, website, country, contacts and categories.

- Required input: `queries`.
- Contact and detail switches: `hasEmail`.
- Leave alone: `proxyConfiguration`.

## trustpilot-reviews-scraper

`khadinakbar/trustpilot-reviews-scraper` · [Store page](https://apify.com/khadinakbar/trustpilot-reviews-scraper)

Extract Trustpilot reviews in bulk with rating, text, reviewer, date, verified status, company reply, TrustScore and a sentiment label.

- Required input: `companyIdentifiers`.

## google-maps-reviews-scraper

`khadinakbar/google-maps-reviews-scraper` · [Store page](https://apify.com/khadinakbar/google-maps-reviews-scraper)

Scrape Google Maps reviews by URL, data ID, Place ID, CID, or business name. Get rating, text, date, owner response, photos, and privacy-safe reviewer hashes.

- Required input: depends on the mode; check the live input.
- Leave alone: `includePersonalData`, `proxyConfiguration`.

## yelp-reviews-scraper

`khadinakbar/yelp-reviews-scraper` · [Store page](https://apify.com/khadinakbar/yelp-reviews-scraper)

Get Yelp reviews from business URLs or slugs: real review dates, star ratings, full text, owner replies, photos and reviewer stats.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `includeContacts`.

## glassdoor-reviews-scraper

`khadinakbar/glassdoor-reviews-scraper` · [Store page](https://apify.com/khadinakbar/glassdoor-reviews-scraper)

Scrape public Glassdoor employee reviews for company reputation research.

- Required input: depends on the mode; check the live input.

# Local businesses source guide

Purpose, required input and care points for each Actor, checked 2026-12-27 against public metadata. Apply the [contact-use gate](../contact-use.md) and [source access gate](../access-safety.md) first, then read the live input and price with `apify actors info <exact-id> --input` before a run.

- **Contact and detail switches:** during discovery, set every switch that collects people, emails or phones to false, including those marked “on by default”. Turn one on only for named, qualified businesses under the contact-use gate. Plain detail, such as an event page or a full job text, may be used when the request needs it and the price allows it.
- **Leave alone** settings are not filled in by VibeLeads. Proxy settings stay at the Actor's default and are never changed to get past a refusal. Keys, webhooks and personal-data options stay empty or off. Set a fallback or address-guessing setting to off or none if it is on by default; if that is not possible, use another Actor.
- Check the actual output rows before mapping them. Summary and error rows are not leads.

## Contents

- [google-maps-leads-scraper](#google-maps-leads-scraper)
- [google-maps-email-extractor](#google-maps-email-extractor)
- [yellow-pages-us-scraper](#yellow-pages-us-scraper)
- [yellow-pages-uae-scraper](#yellow-pages-uae-scraper)
- [apple-maps-business-scraper](#apple-maps-business-scraper)
- [yandex-maps-scraper](#yandex-maps-scraper)
- [naver-map-scraper](#naver-map-scraper)
- [gelbe-seiten-scraper](#gelbe-seiten-scraper)
- [bbb-scraper](#bbb-scraper)
- [houzz-scraper](#houzz-scraper)
- [checkatrade-scraper](#checkatrade-scraper)
- [angi-home-services-scraper](#angi-home-services-scraper)
- [google-local-pack-api](#google-local-pack-api)

## google-maps-leads-scraper

`khadinakbar/google-maps-leads-scraper` · [Store page](https://apify.com/khadinakbar/google-maps-leads-scraper)

Find local businesses on Google Maps by category and place, with name, address, phone, website, rating, hours and a lead score. Several cities and categories per run, with filters and a new-leads-only mode.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `enrichEmails` (on by default), `requireEmail`, `requirePhone`.

## google-maps-email-extractor

`khadinakbar/google-maps-email-extractor` · [Store page](https://apify.com/khadinakbar/google-maps-email-extractor)

Collect published business emails for Google Maps places. A contact-stage route: use it for named, qualified businesses.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `skipWithoutEmail`, `verifyEmails`, `cleanEmails`.

## yellow-pages-us-scraper

`khadinakbar/yellow-pages-us-scraper` · [Store page](https://apify.com/khadinakbar/yellow-pages-us-scraper)

Search YellowPages.com by trade and city. Optional email and hours. Many searches per run.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `enrichDetails`.

## yellow-pages-uae-scraper

`khadinakbar/yellow-pages-uae-scraper` · [Store page](https://apify.com/khadinakbar/yellow-pages-uae-scraper)

UAE business leads from yellowpages-uae.com and yello.ae: phones, WhatsApp, licence and VAT included.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `requirePhone`, `requireEmail`, `findContactsOnWebsite`, `enrichDetails` (on by default).

## apple-maps-business-scraper

`khadinakbar/apple-maps-business-scraper` · [Store page](https://apify.com/khadinakbar/apple-maps-business-scraper)

Scrape public Apple Maps businesses by keyword and city, many cities per run, or by place URL. Returns phone, website, address, opening hours, partner rating, photos and optional emails.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `enrichEmails`, `requirePhone`.
- Leave alone: `proxyConfiguration`.

## yandex-maps-scraper

`khadinakbar/yandex-maps-scraper` · [Store page](https://apify.com/khadinakbar/yandex-maps-scraper)

Scrape Yandex Maps businesses with names, contacts, ratings, opening hours and reviews. Search by query, category and city, or paste place URLs.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `findWebsiteEmails`.
- Leave alone: `internalTest`.

## naver-map-scraper

`khadinakbar/naver-map-scraper` · [Store page](https://apify.com/khadinakbar/naver-map-scraper)

Scrape Korean local businesses from Naver Map by keyword, area plus category, or place URL. Returns name, category, address, coordinates, phone, review scores, amenities and menus.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `enrichDetails` (on by default).
- Leave alone: `proxyConfiguration`.

## gelbe-seiten-scraper

`khadinakbar/gelbe-seiten-scraper` · [Store page](https://apify.com/khadinakbar/gelbe-seiten-scraper)

Gelbe Seiten business scraper with email, phone, website, GPS coordinates, ratings and opening hours. Search by business type and city or postal code.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `enrichDetails` (on by default).

## bbb-scraper

`khadinakbar/bbb-scraper` · [Store page](https://apify.com/khadinakbar/bbb-scraper)

Scrape Better Business Bureau (bbb.org) businesses by keyword + location or profile URL. Returns BBB rating, accreditation, phone, website, address & contacts.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `enrichDetails` (on by default).
- Leave alone: `proxyConfiguration`.

## houzz-scraper

`khadinakbar/houzz-scraper` · [Store page](https://apify.com/khadinakbar/houzz-scraper)

Scrape Houzz professionals and products, including contractors, interior designers and architects, with contact, rating and price data.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `enrichDetails`.

## checkatrade-scraper

`khadinakbar/checkatrade-scraper` · [Store page](https://apify.com/khadinakbar/checkatrade-scraper)

Search and extract public Checkatrade tradesperson profiles with contact, service, rating, and review data.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `requirePhone`.

## angi-home-services-scraper

`khadinakbar/angi-home-services-scraper` · [Store page](https://apify.com/khadinakbar/angi-home-services-scraper)

Scrape Angi home-service pros by trade and US city or ZIP: phone, website, rating, star breakdown, reviews, licences, bonded and insured, years in business, services, hours and job cost summary. Oregon licence check included.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `enrichDetails` (on by default), `requirePhone`, `findBusinessEmail`.

## google-local-pack-api

`khadinakbar/google-local-pack-api` · [Store page](https://apify.com/khadinakbar/google-local-pack-api)

See which businesses Google shows in the Local Pack for each search and location: rank, rating, reviews, address, phone, real website, Place ID and map link. Optional map grid, rival tracking, change since last run, up to 20 places and ID lookup.

- Required input: depends on the mode; check the live input.

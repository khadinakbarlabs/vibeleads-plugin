# Advertising and competitors source guide

Purpose, required input and care points for each Actor, checked 2026-12-27 against public metadata. Apply the [contact-use gate](../contact-use.md) and [source access gate](../access-safety.md) first, then read the live input and price with `apify actors info <exact-id> --input` before a run.

- **Contact and detail switches:** during discovery, set every switch that collects people, emails or phones to false, including those marked “on by default”. Turn one on only for named, qualified businesses under the contact-use gate. Plain detail, such as an event page or a full job text, may be used when the request needs it and the price allows it.
- **Leave alone** settings are not filled in by VibeLeads. Proxy settings stay at the Actor's default and are never changed to get past a refusal. Keys, webhooks and personal-data options stay empty or off. Set a fallback or address-guessing setting to off or none if it is on by default; if that is not possible, use another Actor.
- Check the actual output rows before mapping them. Summary and error rows are not leads.

## Contents

- [meta-ad-library-scraper](#meta-ad-library-scraper)
- [facebook-ads-library-scraper](#facebook-ads-library-scraper)
- [google-ads-transparency-scraper](#google-ads-transparency-scraper)
- [tiktok-ads-library-scraper](#tiktok-ads-library-scraper)
- [pinterest-ads-library-scraper](#pinterest-ads-library-scraper)

## meta-ad-library-scraper

`khadinakbar/meta-ad-library-scraper` · [Store page](https://apify.com/khadinakbar/meta-ad-library-scraper)

Extract Facebook and Instagram ad creatives, spend ranges, impressions, targeting data and landing pages from Meta Ad Library.

- Required input: depends on the mode; check the live input.

## facebook-ads-library-scraper

`khadinakbar/facebook-ads-library-scraper` · [Store page](https://apify.com/khadinakbar/facebook-ads-library-scraper)

Scrape public Meta/Facebook Ad Library ads by keyword, Ad Library URL, advertiser page ID or name, or ad ID. Advertiser, copy, CTA, landing page, media, platforms, dates, spend and reach, plus optional EU/UK audience data.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `enrichDetails`.

## google-ads-transparency-scraper

`khadinakbar/google-ads-transparency-scraper` · [Store page](https://apify.com/khadinakbar/google-ads-transparency-scraper)

Export Google Ads Transparency Center ads by domain, brand or advertiser ID: ad copy, images, run dates, countries, EU reach and new-ad alerts. CSV/JSON.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `enrichDetails` (on by default).

## tiktok-ads-library-scraper

`khadinakbar/tiktok-ads-library-scraper` · [Store page](https://apify.com/khadinakbar/tiktok-ads-library-scraper)

Search TikTok's public Ads Library by advertiser, keyword, business ID or copied library URL for EU/EEA competitor ad research. Returns creative media, advertiser, status, dates, audience estimates, targeting details and source links.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `includeDetails`.

## pinterest-ads-library-scraper

`khadinakbar/pinterest-ads-library-scraper` · [Store page](https://apify.com/khadinakbar/pinterest-ads-library-scraper)

Pinterest Ads Library Scraper exports ads from the Pinterest Ads Repository (EU, Norway, Brazil, Turkey): brand, text, image or video link, run dates, targeting and reach.

- Required input: depends on the mode; check the live input.
- Leave alone: `gender`, `age`.

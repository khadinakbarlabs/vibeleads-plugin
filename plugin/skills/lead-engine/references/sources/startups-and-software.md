# Startups and software source guide

Purpose, required input and care points for each Actor, checked 2026-12-27 against public metadata. Apply the [contact-use gate](../contact-use.md) and [source access gate](../access-safety.md) first, then read the live input and price with `apify actors info <exact-id> --input` before a run.

- **Contact and detail switches:** during discovery, set every switch that collects people, emails or phones to false, including those marked “on by default”. Turn one on only for named, qualified businesses under the contact-use gate. Plain detail, such as an event page or a full job text, may be used when the request needs it and the price allows it.
- **Leave alone** settings are not filled in by VibeLeads. Proxy settings stay at the Actor's default and are never changed to get past a refusal. Keys, webhooks and personal-data options stay empty or off. Set a fallback or address-guessing setting to off or none if it is on by default; if that is not possible, use another Actor.
- Check the actual output rows before mapping them. Summary and error rows are not leads.

## Contents

- [producthunt-scraper-pro](#producthunt-scraper-pro)
- [ycombinator-scraper](#ycombinator-scraper)
- [shopify-app-store-scraper](#shopify-app-store-scraper)
- [salesforce-appexchange-scraper](#salesforce-appexchange-scraper)
- [apify-store-scraper](#apify-store-scraper)
- [startup-investors-scraper](#startup-investors-scraper)
- [pitchbook-scraper](#pitchbook-scraper)
- [acquire-com-scraper](#acquire-com-scraper)

## producthunt-scraper-pro

`khadinakbar/producthunt-scraper-pro` · [Store page](https://apify.com/khadinakbar/producthunt-scraper-pro)

Scrape Product Hunt launches by day, week, month, topic, keyword or URL with votes, ranks, comments, checked websites, verified emails, website contacts, maker LinkedIn, company LinkedIn and tech stack. Export JSON, CSV or Excel.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `onlyWithEmails`, `enrichEmails` (on by default), `verifyEmails` (on by default), `findContacts` (on by default), `websiteContacts`, `makerLinkedIn`, `makerEmails`.

## ycombinator-scraper

`khadinakbar/ycombinator-scraper` · [Store page](https://apify.com/khadinakbar/ycombinator-scraper)

Scrape Y Combinator companies, founders and jobs: filter by batch, industry, region or hiring, with founder bios and socials, open roles with salary, equity and visa, and news.

- Required input: depends on the mode; check the live input.
- Leave alone: `proxyConfiguration`.

## shopify-app-store-scraper

`khadinakbar/shopify-app-store-scraper` · [Store page](https://apify.com/khadinakbar/shopify-app-store-scraper)

Scrape Shopify App Store apps, pricing plans, ratings and merchant reviews by search, category or app URL.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `enrichDetails`.
- Leave alone: `proxyConfiguration`.

## salesforce-appexchange-scraper

`khadinakbar/salesforce-appexchange-scraper` · [Store page](https://apify.com/khadinakbar/salesforce-appexchange-scraper)

Scrape Salesforce AppExchange app listings: name, publisher firmographics (website, email, country, size), pricing plans, edition matrix, supported languages, average rating and review count.

- Required input: depends on the mode; check the live input.
- Leave alone: `proxyConfiguration`.

## apify-store-scraper

`khadinakbar/apify-store-scraper` · [Store page](https://apify.com/khadinakbar/apify-store-scraper)

Pull Apify Store listings with monthly users, success rate, price, price history and who pays usage. Compare Actors, watch changes.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `enrichDetails` (on by default).

## startup-investors-scraper

`khadinakbar/startup-investors-scraper` · [Store page](https://apify.com/khadinakbar/startup-investors-scraper)

Scrape public OpenVC investor lists for startup fundraising: VC firms, angels, family offices and accelerators with check size, stages, thesis, geographies and profile links.

- Required input: `lists`.

## pitchbook-scraper

`khadinakbar/pitchbook-scraper` · [Store page](https://apify.com/khadinakbar/pitchbook-scraper)

Extract public PitchBook profile and research metadata from supplied URLs.

- Required input: depends on the mode; check the live input.

## acquire-com-scraper

`khadinakbar/acquire-com-scraper` · [Store page](https://apify.com/khadinakbar/acquire-com-scraper)

Read public startup-for-sale listings from Acquire.com, Empire Flippers and similar sites: asking price, revenue, profit, multiples and niche.

- Required input: depends on the mode; check the live input.
- Leave alone: `alertWebhookUrl`, `alertWebhookHeaders`, `slackWebhookUrl`, `discordWebhookUrl`, `telegramBotToken`, `whatsappAccessToken`, `proxyConfiguration`.

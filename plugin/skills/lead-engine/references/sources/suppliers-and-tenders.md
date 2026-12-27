# Suppliers and tenders source guide

Purpose, required input and care points for each Actor, checked 2026-12-27 against public metadata. Apply the [contact-use gate](../contact-use.md) and [source access gate](../access-safety.md) first, then read the live input and price with `apify actors info <exact-id> --input` before a run.

- **Contact and detail switches:** during discovery, set every switch that collects people, emails or phones to false, including those marked “on by default”. Turn one on only for named, qualified businesses under the contact-use gate. Plain detail, such as an event page or a full job text, may be used when the request needs it and the price allows it.
- **Leave alone** settings are not filled in by VibeLeads. Proxy settings stay at the Actor's default and are never changed to get past a refusal. Keys, webhooks and personal-data options stay empty or off. Set a fallback or address-guessing setting to off or none if it is on by default; if that is not possible, use another Actor.
- Check the actual output rows before mapping them. Summary and error rows are not leads.

## Contents

- [alibaba-listings-scraper](#alibaba-listings-scraper)
- [thomasnet-suppliers-scraper](#thomasnet-suppliers-scraper)
- [importyeti-scraper](#importyeti-scraper)
- [sam-gov-scraper](#sam-gov-scraper)
- [scrape-public-tenders](#scrape-public-tenders)

## alibaba-listings-scraper

`khadinakbar/alibaba-listings-scraper` · [Store page](https://apify.com/khadinakbar/alibaba-listings-scraper)

Search Alibaba.com B2B listings by keyword or URL, with title, price range, MOQ, supplier name, country, years, verified, Gold and Trade Assurance flags, rating and image. Filter by price, MOQ, supplier country and years, verified-only and Trade Assurance-only.

- Required input: depends on the mode; check the live input.
- Leave alone: `proxyConfiguration`.

## thomasnet-suppliers-scraper

`khadinakbar/thomasnet-suppliers-scraper` · [Store page](https://apify.com/khadinakbar/thomasnet-suppliers-scraper)

Scrape industrial suppliers from ThomasNet by keyword. Returns fast listing rows: supplier name, city and state, headline and ThomasNet profile link.

- Required input: depends on the mode; check the live input.

## importyeti-scraper

`khadinakbar/importyeti-scraper` · [Store page](https://apify.com/khadinakbar/importyeti-scraper)

Search ImportYeti US Customs records for importer and supplier profiles: name, type, country, address, total shipments and latest shipment date, plus top suppliers or buyers, HS codes, port lanes and recent bills of lading.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `includeContacts`.

## sam-gov-scraper

`khadinakbar/sam-gov-scraper` · [Store page](https://apify.com/khadinakbar/sam-gov-scraper)

Find U.S. federal contract opportunities on SAM.gov with deadlines, set-asides, agency contacts, attachments and direct links.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `includeWinnerContacts`.

## scrape-public-tenders

`khadinakbar/scrape-public-tenders` · [Store page](https://apify.com/khadinakbar/scrape-public-tenders)

Public Tenders Scraper: scrape bids and contract awards from EU TED, UK Find a Tender, Contracts Finder, Scotland, Germany, France and the Netherlands. Filter by keyword, CPV, buyer, value and deadline.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `includeWinnerEmail`.
- Leave alone: `webhookUrl`.

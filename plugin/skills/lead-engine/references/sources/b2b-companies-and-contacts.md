# B2B companies and contacts source guide

Purpose, required input and care points for each Actor, checked 2026-12-27 against public metadata. Apply the [contact-use gate](../contact-use.md) and [source access gate](../access-safety.md) first, then read the live input and price with `apify actors info <exact-id> --input` before a run.

- **Contact and detail switches:** during discovery, set every switch that collects people, emails or phones to false, including those marked “on by default”. Turn one on only for named, qualified businesses under the contact-use gate. Plain detail, such as an event page or a full job text, may be used when the request needs it and the price allows it.
- **Leave alone** settings are not filled in by VibeLeads. Proxy settings stay at the Actor's default and are never changed to get past a refusal. Keys, webhooks and personal-data options stay empty or off. Set a fallback or address-guessing setting to off or none if it is on by default; if that is not possible, use another Actor.
- Check the actual output rows before mapping them. Summary and error rows are not leads.

## Contents

- [b2b-lead-finder-enrichment](#b2b-lead-finder-enrichment)
- [universal-lead-finder](#universal-lead-finder)
- [lead-finder-pro](#lead-finder-pro)
- [linkedin-company-search-scraper](#linkedin-company-search-scraper)
- [linkedin-company-profile-scraper](#linkedin-company-profile-scraper)
- [linkedin-company-by-domain-scraper](#linkedin-company-by-domain-scraper)
- [linkedin-company-finder-from-website](#linkedin-company-finder-from-website)
- [linkedin-people-search-scraper](#linkedin-people-search-scraper)
- [linkedin-profile-details-scraper](#linkedin-profile-details-scraper)
- [linkedin-company-employee-scraper](#linkedin-company-employee-scraper)
- [dnb-companies-scraper](#dnb-companies-scraper)
- [apollo-alternative](#apollo-alternative)
- [snov-io-alternative](#snov-io-alternative)

## b2b-lead-finder-enrichment

`khadinakbar/b2b-lead-finder-enrichment` · [Store page](https://apify.com/khadinakbar/b2b-lead-finder-enrichment)

Get a CRM-ready B2B lead file from Google Maps: business name, phone, address, rating, website and up to 3 ranked emails per business with a mail-server check.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `enableEnrichment`.

## universal-lead-finder

`khadinakbar/universal-lead-finder` · [Store page](https://apify.com/khadinakbar/universal-lead-finder)

Find B2B leads for any niche and location through Google search and a website crawl, with business name, emails, phones, social links and a lead score.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `crawlWebsites` (on by default), `includeSubpages` (on by default), `findOwnerName` (on by default).
- Leave alone: `proxyConfiguration`.

## lead-finder-pro

`khadinakbar/lead-finder-pro` · [Store page](https://apify.com/khadinakbar/lead-finder-pro)

Find scored public-business leads from Google organic results, with transparent source links and website-found contact routes.

- Required input: `searchQueries`.
- Contact and detail switches: `enrichContacts` (on by default).

## linkedin-company-search-scraper

`khadinakbar/linkedin-company-search-scraper` · [Store page](https://apify.com/khadinakbar/linkedin-company-search-scraper)

Find LinkedIn companies by keyword, industry, size and location. Free match count, many searches per run, watch mode for new companies, similar companies, and optional details: exact headcount, website, founded year and head office.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `enrich`.

## linkedin-company-profile-scraper

`khadinakbar/linkedin-company-profile-scraper` · [Store page](https://apify.com/khadinakbar/linkedin-company-profile-scraper)

Scrape public LinkedIn company profiles. Returns company name, industry, size, location, website, description, and employee signals.

- Required input: `companyUrls`.
- Contact and detail switches: `includeEmployeesSample`.

## linkedin-company-by-domain-scraper

`khadinakbar/linkedin-company-by-domain-scraper` · [Store page](https://apify.com/khadinakbar/linkedin-company-by-domain-scraper)

Turn company websites into their public LinkedIn company pages, each with a match score and where it was found. Optional industry, size, headquarters and followers.

- Required input: `domains`.

## linkedin-company-finder-from-website

`khadinakbar/linkedin-company-finder-from-website` · [Store page](https://apify.com/khadinakbar/linkedin-company-finder-from-website)

Find public LinkedIn company pages from website URLs or domains, with the page URL, company name and match confidence.

- Required input: `websites`.
- Contact and detail switches: `enrichCompany`.

## linkedin-people-search-scraper

`khadinakbar/linkedin-people-search-scraper` · [Store page](https://apify.com/khadinakbar/linkedin-people-search-scraper)

Find public LinkedIn people by job title, company, school, location or keywords, one row per person with name, headline, company and profile URL. Optional enrichment adds About, work history and follower count.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `enrichProfiles` (on by default), `includeEmail`.

## linkedin-profile-details-scraper

`khadinakbar/linkedin-profile-details-scraper` · [Store page](https://apify.com/khadinakbar/linkedin-profile-details-scraper)

Read public LinkedIn profile details from a profile URL or handle: name, About, location, current company, dated jobs and education.

- Required input: `profileUrls`.

## linkedin-company-employee-scraper

`khadinakbar/linkedin-company-employee-scraper` · [Store page](https://apify.com/khadinakbar/linkedin-company-employee-scraper)

Get employees of LinkedIn companies from a company URL or just the company name: profile URL, name, headline, title and location, each graded for current-employer confidence with the matched title/location filters.

- Required input: `companyUrls`.
- Leave alone: `includeProfileDetails`, `proxyConfiguration`, `deriveEmails`.

## dnb-companies-scraper

`khadinakbar/dnb-companies-scraper` · [Store page](https://apify.com/khadinakbar/dnb-companies-scraper)

Scrape Dun & Bradstreet business directory companies — firmographics, DUNS, revenue, address, NAICS industries.

- Required input: depends on the mode; check the live input.

## apollo-alternative

`khadinakbar/apollo-alternative` · [Store page](https://apify.com/khadinakbar/apollo-alternative)

Find public B2B prospects from role, company, industry, and location queries. Export LinkedIn profile URLs, headlines, source queries, ranks, and timestamps to build a source-linked prospect-review list.

- Required input: depends on the mode; check the live input.
- Independent Actor. Not access to, or affiliated with, the vendor in its name.

## snov-io-alternative

`khadinakbar/snov-io-alternative` · [Store page](https://apify.com/khadinakbar/snov-io-alternative)

Find business emails published on company websites, up to 1,000 sites per run. Every email comes with its exact source page, time, role or personal label and confidence. Nothing is guessed.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `onlyNewEmails`, `includePhonesAndSocials`.
- Leave alone: `useFallbackRoutes` (on by default).
- Independent Actor. Not access to, or affiliated with, the vendor in its name.

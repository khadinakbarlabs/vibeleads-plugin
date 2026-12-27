# Hiring and expansion source guide

Purpose, required input and care points for each Actor, checked 2026-12-27 against public metadata. Apply the [contact-use gate](../contact-use.md) and [source access gate](../access-safety.md) first, then read the live input and price with `apify actors info <exact-id> --input` before a run.

- **Contact and detail switches:** during discovery, set every switch that collects people, emails or phones to false, including those marked “on by default”. Turn one on only for named, qualified businesses under the contact-use gate. Plain detail, such as an event page or a full job text, may be used when the request needs it and the price allows it.
- **Leave alone** settings are not filled in by VibeLeads. Proxy settings stay at the Actor's default and are never changed to get past a refusal. Keys, webhooks and personal-data options stay empty or off. Set a fallback or address-guessing setting to off or none if it is on by default; if that is not possible, use another Actor.
- Check the actual output rows before mapping them. Summary and error rows are not leads.

## Contents

- [linkedin-jobs-scraper](#linkedin-jobs-scraper)
- [linkedin-company-jobs-scraper](#linkedin-company-jobs-scraper)
- [indeed-job-scraper](#indeed-job-scraper)
- [google-jobs-scraper](#google-jobs-scraper)
- [wellfound-jobs-scraper](#wellfound-jobs-scraper)
- [glassdoor-jobs-scraper](#glassdoor-jobs-scraper)
- [greenhouse-jobs-scraper](#greenhouse-jobs-scraper)
- [lever-jobs-scraper](#lever-jobs-scraper)
- [ashby-jobs-scraper](#ashby-jobs-scraper)
- [workable-jobs-scraper](#workable-jobs-scraper)
- [workday-jobs-scraper](#workday-jobs-scraper)
- [career-site-job-scraper](#career-site-job-scraper)
- [hiringcafe-jobs-scraper](#hiringcafe-jobs-scraper)
- [remote-jobs-aggregator](#remote-jobs-aggregator)
- [multiple-job-board-scraper](#multiple-job-board-scraper)
- [jobs-sh-scraper](#jobs-sh-scraper)
- [bayt-jobs-scraper](#bayt-jobs-scraper)
- [gulftalent-job-scraper](#gulftalent-job-scraper)
- [seek-job-scraper](#seek-job-scraper)
- [stepstone-jobs-scraper](#stepstone-jobs-scraper)

## linkedin-jobs-scraper

`khadinakbar/linkedin-jobs-scraper` · [Store page](https://apify.com/khadinakbar/linkedin-jobs-scraper)

Search public LinkedIn jobs by keyword and place: title, company, posting date, pay period, remote or hybrid, skills, applicants and description.

- Required input: depends on the mode; check the live input.

## linkedin-company-jobs-scraper

`khadinakbar/linkedin-company-jobs-scraper` · [Store page](https://apify.com/khadinakbar/linkedin-company-jobs-scraper)

Scrape a LinkedIn company's live job postings: title, location, postedAt, apply URL + optional description, applicants, seniority, plus company metadata.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `enrichJobDetails`, `enrichCompany` (on by default).

## indeed-job-scraper

`khadinakbar/indeed-job-scraper` · [Store page](https://apify.com/khadinakbar/indeed-job-scraper)

Indeed scraper for jobs: scrape Indeed.com job listings by keyword or URL. Get job title, company, parsed salary range, remote or hybrid flag, job type, benefits and full description.

- Required input: depends on the mode; check the live input.
- Leave alone: `resultsWebhookUrl`, `alertWebhookUrl`.

## google-jobs-scraper

`khadinakbar/google-jobs-scraper` · [Store page](https://apify.com/khadinakbar/google-jobs-scraper)

Search Google Jobs: title, company, location, salary and currency, apply links and posting date. Salary and company filters and a new-jobs-only mode.

- Required input: depends on the mode; check the live input.

## wellfound-jobs-scraper

`khadinakbar/wellfound-jobs-scraper` · [Store page](https://apify.com/khadinakbar/wellfound-jobs-scraper)

Scrape Wellfound startup jobs with salary, equity, remote status, skills, company data and apply URLs.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `enrichDetails`.
- Leave alone: `proxyConfiguration`.

## glassdoor-jobs-scraper

`khadinakbar/glassdoor-jobs-scraper` · [Store page](https://apify.com/khadinakbar/glassdoor-jobs-scraper)

Search Glassdoor jobs: salary and its source, employer rating, skills, easy-apply and remote filters. Up to 1,000 jobs per run.

- Required input: depends on the mode; check the live input.

## greenhouse-jobs-scraper

`khadinakbar/greenhouse-jobs-scraper` · [Store page](https://apify.com/khadinakbar/greenhouse-jobs-scraper)

Get public Greenhouse job postings with pay ranges, deadlines, remote flag and apply links. Enter company names, websites or board tokens.

- Required input: depends on the mode; check the live input.

## lever-jobs-scraper

`khadinakbar/lever-jobs-scraper` · [Store page](https://apify.com/khadinakbar/lever-jobs-scraper)

Get every open job from public Lever career boards, including European-hosted boards. Start from a board link or just a company name. Returns titles, teams, locations, pay when posted, full descriptions and apply links.

- Required input: depends on the mode; check the live input.

## ashby-jobs-scraper

`khadinakbar/ashby-jobs-scraper` · [Store page](https://apify.com/khadinakbar/ashby-jobs-scraper)

Read public Ashby job boards: company names, numeric pay, city and country, remote and pay filters, plus lookup by company name.

- Required input: depends on the mode; check the live input.

## workable-jobs-scraper

`khadinakbar/workable-jobs-scraper` · [Store page](https://apify.com/khadinakbar/workable-jobs-scraper)

Scrape every open job from Workable company boards: titles, locations, teams, numeric salary, descriptions, workplace type and direct apply links as clean JSON.

- Required input: `companies`.

## workday-jobs-scraper

`khadinakbar/workday-jobs-scraper` · [Store page](https://apify.com/khadinakbar/workday-jobs-scraper)

Extract public Workday jobs, descriptions, locations, and apply URLs from company career boards for recruiting and hiring research.

- Required input: depends on the mode; check the live input.
- Leave alone: `useApifyProxy`.

## career-site-job-scraper

`khadinakbar/career-site-job-scraper` · [Store page](https://apify.com/khadinakbar/career-site-job-scraper)

Scrape live jobs from company career pages or company names. Auto-detects 12 hiring systems: Greenhouse, Lever, Ashby, Workday and more. Title, location, salary, remote flag, department, apply link. New-jobs-only mode for daily lists.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `enrichDescriptions` (on by default).
- Leave alone: `proxyConfiguration`.

## hiringcafe-jobs-scraper

`khadinakbar/hiringcafe-jobs-scraper` · [Store page](https://apify.com/khadinakbar/hiringcafe-jobs-scraper)

Extract public HiringCafe job-search results with normalized job, compensation, skills, and company fields. Use for recruiting research and labor-market analysis; returns one validated record per listing.

- Required input: depends on the mode; check the live input.

## remote-jobs-aggregator

`khadinakbar/remote-jobs-aggregator` · [Store page](https://apify.com/khadinakbar/remote-jobs-aggregator)

Remote jobs from Remote OK, Jobicy, Arbeitnow and We Work Remotely in one deduplicated feed. Filters: keyword, region, salary, type, new-only. Every row names its source.

- Required input: depends on the mode; check the live input.

## multiple-job-board-scraper

`khadinakbar/multiple-job-board-scraper` · [Store page](https://apify.com/khadinakbar/multiple-job-board-scraper)

Search 9 public job boards in one run. One clean list with no duplicates, plus salary, seniority, location and date filters.

- Required input: depends on the mode; check the live input.

## jobs-sh-scraper

`khadinakbar/jobs-sh-scraper` · [Store page](https://apify.com/khadinakbar/jobs-sh-scraper)

Extract public Jobs SHZ vacancies in Schleswig-Holstein with employer, city, salary when published, job type, industry, coordinates and application links. Filter by job type, industry, city, remote work or date; schedule it to get only new jobs.

- Required input: depends on the mode; check the live input.

## bayt-jobs-scraper

`khadinakbar/bayt-jobs-scraper` · [Store page](https://apify.com/khadinakbar/bayt-jobs-scraper)

Search Bayt job listings by keyword, market, category, or public URL. Receive titles, companies, locations, snippets, job IDs, and apply URLs for MENA hiring research.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `extractContacts` (on by default).

## gulftalent-job-scraper

`khadinakbar/gulftalent-job-scraper` · [Store page](https://apify.com/khadinakbar/gulftalent-job-scraper)

Search public GulfTalent jobs across six Gulf markets or scrape direct search URLs. Filter by country, city, category and date. Get disclosed salary in USD, descriptions, an agent summary and optional new-jobs-only monitoring.

- Required input: depends on the mode; check the live input.
- Leave alone: `proxyCountry`.

## seek-job-scraper

`khadinakbar/seek-job-scraper` · [Store page](https://apify.com/khadinakbar/seek-job-scraper)

Search public SEEK Australia and New Zealand jobs by keyword, filters or job URL, with full ad text and parsed pay.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `onlyWithContacts`, `includeDetails` (on by default), `extractContacts` (on by default).
- Leave alone: `proxyMode`.

## stepstone-jobs-scraper

`khadinakbar/stepstone-jobs-scraper` · [Store page](https://apify.com/khadinakbar/stepstone-jobs-scraper)

Scrape StepStone.de job postings by keyword and German city or region, with title, company, location, remote option, employment type, posting date, full description and apply link.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `enrichDetails` (on by default).

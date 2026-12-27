# Events and partnerships source guide

Purpose, required input and care points for each Actor, checked 2026-12-27 against public metadata. Apply the [contact-use gate](../contact-use.md) and [source access gate](../access-safety.md) first, then read the live input and price with `apify actors info <exact-id> --input` before a run.

- **Contact and detail switches:** during discovery, set every switch that collects people, emails or phones to false, including those marked “on by default”. Turn one on only for named, qualified businesses under the contact-use gate. Plain detail, such as an event page or a full job text, may be used when the request needs it and the price allows it.
- **Leave alone** settings are not filled in by VibeLeads. Proxy settings stay at the Actor's default and are never changed to get past a refusal. Keys, webhooks and personal-data options stay empty or off. Set a fallback or address-guessing setting to off or none if it is on by default; if that is not possible, use another Actor.
- Check the actual output rows before mapping them. Summary and error rows are not leads.

## Contents

- [eventbrite-events-scraper](#eventbrite-events-scraper)
- [10times-events-scraper](#10times-events-scraper)
- [meetup-events-scraper](#meetup-events-scraper)
- [beehiiv-newsletter-scraper](#beehiiv-newsletter-scraper)
- [substack-posts-scraper](#substack-posts-scraper)
- [scrape-luma-events](#scrape-luma-events)

## eventbrite-events-scraper

`khadinakbar/eventbrite-events-scraper` · [Store page](https://apify.com/khadinakbar/eventbrite-events-scraper)

Scrape Eventbrite events by URL, city, category, date or free-text search, with 30+ fields per event: title, ISO dates, venue with GPS coordinates, organizer, ticket prices, tags and images.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `includeDetails` (on by default).
- Leave alone: `proxyConfiguration`.

## 10times-events-scraper

`khadinakbar/10times-events-scraper` · [Store page](https://apify.com/khadinakbar/10times-events-scraper)

Scrape trade shows, conferences and exhibitions from 10times.com, covering 200K+ events in 100+ industries. Flat records include ISO dates, venue with GPS, organizer, categories, visitor estimates and event URL, from URLs, search or city.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `includeDetails` (on by default).

## meetup-events-scraper

`khadinakbar/meetup-events-scraper` · [Store page](https://apify.com/khadinakbar/meetup-events-scraper)

Scrape public Meetup.com events by keyword and location, group URL or event URL.

- Required input: depends on the mode; check the live input.
- Leave alone: `proxyConfiguration`.

## beehiiv-newsletter-scraper

`khadinakbar/beehiiv-newsletter-scraper` · [Store page](https://apify.com/khadinakbar/beehiiv-newsletter-scraper)

Scrape Beehiiv newsletters for posts, authors and newsletter metadata to support content discovery.

- Required input: depends on the mode; check the live input.

## substack-posts-scraper

`khadinakbar/substack-posts-scraper` · [Store page](https://apify.com/khadinakbar/substack-posts-scraper)

Scrape Substack newsletter posts from any publication on a subdomain or custom domain. Returns full post text, engagement, tags and paywall status.

- Required input: depends on the mode; check the live input.
- Leave alone: `proxyConfiguration`.

## scrape-luma-events

`khadinakbar/scrape-luma-events` · [Store page](https://apify.com/khadinakbar/scrape-luma-events)

Collect public Luma events and organiser profiles by city, category, search word, calendar or link, with date, price and format filters. Attendee and guest lists are never collected.

- Required input: depends on the mode; check the live input.

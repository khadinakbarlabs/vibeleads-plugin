# Creators and agencies source guide

Purpose, required input and care points for each Actor, checked 2026-12-27 against public metadata. Apply the [contact-use gate](../contact-use.md) and [source access gate](../access-safety.md) first, then read the live input and price with `apify actors info <exact-id> --input` before a run.

- **Contact and detail switches:** during discovery, set every switch that collects people, emails or phones to false, including those marked “on by default”. Turn one on only for named, qualified businesses under the contact-use gate. Plain detail, such as an event page or a full job text, may be used when the request needs it and the price allows it.
- **Leave alone** settings are not filled in by VibeLeads. Proxy settings stay at the Actor's default and are never changed to get past a refusal. Keys, webhooks and personal-data options stay empty or off. Set a fallback or address-guessing setting to off or none if it is on by default; if that is not possible, use another Actor.
- Check the actual output rows before mapping them. Summary and error rows are not leads.

## Contents

- [instagram-niche-influencer-finder](#instagram-niche-influencer-finder)
- [instagram-user-search-scraper](#instagram-user-search-scraper)
- [instagram-profile-stats-scraper](#instagram-profile-stats-scraper)
- [instagram-contact-scraper](#instagram-contact-scraper)
- [tiktok-user-search-scraper](#tiktok-user-search-scraper)
- [tiktok-shop-creators-scraper](#tiktok-shop-creators-scraper)
- [youtube-channel-search-scraper](#youtube-channel-search-scraper)
- [youtube-channel-scraper](#youtube-channel-scraper)
- [youtube-channel-email-extractor](#youtube-channel-email-extractor)
- [social-media-influencer-scraper](#social-media-influencer-scraper)

## instagram-niche-influencer-finder

`khadinakbar/instagram-niche-influencer-finder` · [Store page](https://apify.com/khadinakbar/instagram-niche-influencer-finder)

Find Instagram influencers by niche: describe a topic like 'vegan skincare' or paste known usernames, and get a ranked shortlist with followers, average and median engagement rate, niche score, last-post age and public email.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `requireEmail`, `scanLinkInBioForEmail` (on by default).

## instagram-user-search-scraper

`khadinakbar/instagram-user-search-scraper` · [Store page](https://apify.com/khadinakbar/instagram-user-search-scraper)

Instagram User Search Scraper: find public accounts by keyword and place, then filter by followers, account type, verified badge or bio words. Rows have bio, counts, category, links and any email or phone in the bio.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `parseContacts` (on by default), `emailOnly`.
- Leave alone: `includePrivateProfiles`.

## instagram-profile-stats-scraper

`khadinakbar/instagram-profile-stats-scraper` · [Store page](https://apify.com/khadinakbar/instagram-profile-stats-scraper)

Bulk-scrape public Instagram follower, following and post counts from usernames, @handles or profile URLs.

- Required input: `usernames`.

## instagram-contact-scraper

`khadinakbar/instagram-contact-scraper` · [Store page](https://apify.com/khadinakbar/instagram-contact-scraper)

Find published business emails and phone numbers on public Instagram profiles, link pages and the linked website. A contact-stage route: use it for named, qualified businesses.

- Required input: `usernames`.
- Contact and detail switches: `onlyWithContact`, `payOnlyForContacts`, `emailCheck`.

## tiktok-user-search-scraper

`khadinakbar/tiktok-user-search-scraper` · [Store page](https://apify.com/khadinakbar/tiktok-user-search-scraper)

TikTok user scraper: search TikTok users by keyword and get public creator profiles with handles, bios, follower counts, verification, avatars and profile URLs.

- Required input: `searchQueries`.

## tiktok-shop-creators-scraper

`khadinakbar/tiktok-shop-creators-scraper` · [Store page](https://apify.com/khadinakbar/tiktok-shop-creators-scraper)

Find TikTok Shop creators and affiliates by niche keyword. Each row has followers, engagement, bio and link-in-bio emails, and the products in their public Shop showcase with price, rating, units sold and a sales-value estimate.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `requireBioEmail`, `onlyWithEmail`.

## youtube-channel-search-scraper

`khadinakbar/youtube-channel-search-scraper` · [Store page](https://apify.com/khadinakbar/youtube-channel-search-scraper)

Search public YouTube channels by keyword. Returns channel name, handle, numeric subscriber and video counts and verification, with subscriber filters and optional About-page enrichment.

- Required input: `searchQueries`.
- Contact and detail switches: `enrichProfiles`.
- Leave alone: `fallbackMode`, `proxyConfiguration`.

## youtube-channel-scraper

`khadinakbar/youtube-channel-scraper` · [Store page](https://apify.com/khadinakbar/youtube-channel-scraper)

Scrape public YouTube channel profiles and recent videos by URL, channel ID or @handle, with subscribers, views, links, country, tags and video listings.

- Required input: `channelUrls`.
- Contact and detail switches: `includeChannelEmails`.

## youtube-channel-email-extractor

`khadinakbar/youtube-channel-email-extractor` · [Store page](https://apify.com/khadinakbar/youtube-channel-email-extractor)

Find published business emails for YouTube channels, filtered by topic, subscribers, country and activity. A contact-stage route.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `onlyWithEmail`, `scrapeWebsite` (on by default), `followLinkAggregators` (on by default), `collectAllEmails`, `verifyEmails` (on by default), `dedupeEmails` (on by default).
- Leave alone: `proxyConfiguration`.

## social-media-influencer-scraper

`khadinakbar/social-media-influencer-scraper` · [Store page](https://apify.com/khadinakbar/social-media-influencer-scraper)

Scrape public Instagram, TikTok, and YouTube creators by keyword or profile URL. Returns normalized audience, verification, bio, and profile-link data for influencer research.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `onlyWithEmail`, `includeCreatorEmails`.

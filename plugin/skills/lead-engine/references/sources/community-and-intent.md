# Community and intent source guide

Purpose, required input and care points for each Actor, checked 2026-12-27 against public metadata. Apply the [contact-use gate](../contact-use.md) and [source access gate](../access-safety.md) first, then read the live input and price with `apify actors info <exact-id> --input` before a run.

- **Contact and detail switches:** during discovery, set every switch that collects people, emails or phones to false, including those marked “on by default”. Turn one on only for named, qualified businesses under the contact-use gate. Plain detail, such as an event page or a full job text, may be used when the request needs it and the price allows it.
- **Leave alone** settings are not filled in by VibeLeads. Proxy settings stay at the Actor's default and are never changed to get past a refusal. Keys, webhooks and personal-data options stay empty or off. Set a fallback or address-guessing setting to off or none if it is on by default; if that is not possible, use another Actor.
- Check the actual output rows before mapping them. Summary and error rows are not leads.

## Contents

- [reddit-search-scraper](#reddit-search-scraper)
- [reddit-comments-search-scraper](#reddit-comments-search-scraper)
- [reddit-subreddit-search-scraper](#reddit-subreddit-search-scraper)
- [linkedin-post-search-scraper](#linkedin-post-search-scraper)
- [linkedin-company-posts-scraper](#linkedin-company-posts-scraper)
- [x-twitter-search-scraper](#x-twitter-search-scraper)
- [search-bluesky-posts](#search-bluesky-posts)
- [threads-search-scraper](#threads-search-scraper)
- [quora-scraper](#quora-scraper)
- [github-deep-scraper](#github-deep-scraper)
- [facebook-groups-search-scraper](#facebook-groups-search-scraper)
- [skool-community-scraper](#skool-community-scraper)
- [google-forums-search-scraper](#google-forums-search-scraper)

## reddit-search-scraper

`khadinakbar/reddit-search-scraper` · [Store page](https://apify.com/khadinakbar/reddit-search-scraper)

Search public Reddit posts by keyword, phrase or subreddit, with title, body, subreddit, author, score, comment count and date. Sort by relevance, new, top or comments.

- Required input: depends on the mode; check the live input.

## reddit-comments-search-scraper

`khadinakbar/reddit-comments-search-scraper` · [Store page](https://apify.com/khadinakbar/reddit-comments-search-scraper)

Search public Reddit comments by keyword and get clean, structured records for social listening and research.

- Required input: depends on the mode; check the live input.

## reddit-subreddit-search-scraper

`khadinakbar/reddit-subreddit-search-scraper` · [Store page](https://apify.com/khadinakbar/reddit-subreddit-search-scraper)

Find public Reddit communities by keyword. Each row has the subreddit name and link, weekly active users, description, icon, creation date and NSFW flag, ranked by relevance or activity.

- Required input: depends on the mode; check the live input.

## linkedin-post-search-scraper

`khadinakbar/linkedin-post-search-scraper` · [Store page](https://apify.com/khadinakbar/linkedin-post-search-scraper)

Search public LinkedIn posts by one or many keywords. Filter by date range, author, company, mentions and content type, sort by newest, skip posts you already have. Returns text, author headline, likes, comments, shares and media.

- Required input: depends on the mode; check the live input.

## linkedin-company-posts-scraper

`khadinakbar/linkedin-company-posts-scraper` · [Store page](https://apify.com/khadinakbar/linkedin-company-posts-scraper)

Read public LinkedIn company posts from a company URL or slug, with a posted-since date filter. Each row has post text, URL, date and media.

- Required input: `companyUrls`.
- Contact and detail switches: `includeCompanyProfile` (on by default), `enrichPosts`.

## x-twitter-search-scraper

`khadinakbar/x-twitter-search-scraper` · [Store page](https://apify.com/khadinakbar/x-twitter-search-scraper)

Search X (Twitter) by keyword, hashtag, user or advanced search. Collect tweets, photos and media in big runs with date ranges and free filters. Export to JSON, CSV or Excel.

- Required input: depends on the mode; check the live input.

## search-bluesky-posts

`khadinakbar/search-bluesky-posts` · [Store page](https://apify.com/khadinakbar/search-bluesky-posts)

Search public Bluesky posts by keyword, phrase, hashtag, language and date. Use the post search only; do not export follower lists.

- Required input: depends on the mode; check the live input.

## threads-search-scraper

`khadinakbar/threads-search-scraper` · [Store page](https://apify.com/khadinakbar/threads-search-scraper)

Search Meta Threads by keyword for public posts or by username for profiles. Each post row has text, hashtags, mentions, likes, replies, reposts, media URLs and author data; results are de-duplicated across queries.

- Required input: `queries`.

## quora-scraper

`khadinakbar/quora-scraper` · [Store page](https://apify.com/khadinakbar/quora-scraper)

Scrape Quora from a question, profile, space or topic URL, or a keyword, with the target type auto-detected.

- Required input: depends on the mode; check the live input.

## github-deep-scraper

`khadinakbar/github-deep-scraper` · [Store page](https://apify.com/khadinakbar/github-deep-scraper)

Read public GitHub repositories, issues, releases, dependencies and trending projects to find products and technology use. Do not collect follower or user lists.

- Required input: `mode`.
- Contact and detail switches: `includeOwnerDetails`.
- Leave alone: `includeCommitEmails`.

## facebook-groups-search-scraper

`khadinakbar/facebook-groups-search-scraper` · [Store page](https://apify.com/khadinakbar/facebook-groups-search-scraper)

Facebook group finder: search by keyword or link and get every group with its exact member count and public or private label, plus activity and contacts from the description. Track up to 500 groups and see members gained since last check. Only-new mode.

- Required input: depends on the mode; check the live input.

## skool-community-scraper

`khadinakbar/skool-community-scraper` · [Store page](https://apify.com/khadinakbar/skool-community-scraper)

Find public Skool.com communities by keyword, with pricing, member counts and community details.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `includeOwnerProfile` (on by default).
- Leave alone: `proxyConfiguration`.

## google-forums-search-scraper

`khadinakbar/google-forums-search-scraper` · [Store page](https://apify.com/khadinakbar/google-forums-search-scraper)

Scrape Google's Forums tab: public discussion threads from Reddit, Quora, Stack Overflow and other forums, with community, comment and answer counts, dates, snippets, related threads and an agentSummary per row.

- Required input: `queries`.

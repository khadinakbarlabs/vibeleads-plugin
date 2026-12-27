# Public contact quality source guide

Purpose, required input and care points for each Actor, checked 2026-12-27 against public metadata. Apply the [contact-use gate](../contact-use.md) and [source access gate](../access-safety.md) first, then read the live input and price with `apify actors info <exact-id> --input` before a run.

- **Contact and detail switches:** during discovery, set every switch that collects people, emails or phones to false, including those marked “on by default”. Turn one on only for named, qualified businesses under the contact-use gate. Plain detail, such as an event page or a full job text, may be used when the request needs it and the price allows it.
- **Leave alone** settings are not filled in by VibeLeads. Proxy settings stay at the Actor's default and are never changed to get past a refusal. Keys, webhooks and personal-data options stay empty or off. Set a fallback or address-guessing setting to off or none if it is on by default; if that is not possible, use another Actor.
- Check the actual output rows before mapping them. Summary and error rows are not leads.

## Contents

- [contact-details-scraper](#contact-details-scraper)
- [bulk-website-contact-extractor](#bulk-website-contact-extractor)
- [email-address-validator](#email-address-validator)

## contact-details-scraper

`khadinakbar/contact-details-scraper` · [Store page](https://apify.com/khadinakbar/contact-details-scraper)

Turn a list of business websites into one row per domain with published emails, phones, social profiles and address.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `checkEmailDomains` (on by default), `extractEmails` (on by default), `extractPhones` (on by default).
- Leave alone: `proxyConfig`.

## bulk-website-contact-extractor

`khadinakbar/bulk-website-contact-extractor` · [Store page](https://apify.com/khadinakbar/bulk-website-contact-extractor)

Paste a list of business websites and get one row per site with published emails, phones, social links and address.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `followContactPages` (on by default), `checkEmailDomains` (on by default).
- Leave alone: `proxyConfiguration`.

## email-address-validator

`khadinakbar/email-address-validator` · [Store page](https://apify.com/khadinakbar/email-address-validator)

Check a supplied list of emails for format, mail servers, throwaway domains, shared inboxes and typos. Each email gets a status and a reason. Not proof that a mailbox accepts mail.

- Required input: depends on the mode; check the live input.

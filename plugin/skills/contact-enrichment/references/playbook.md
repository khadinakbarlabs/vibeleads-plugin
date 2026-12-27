# Contact Enrichment playbook

Contact-details and bulk-website contact routes inspect official business sites. `email-address-validator` checks addresses the user supplies or a business has published; it does not find or guess addresses.

Waterfall: official public contact page → company business channel → relevant public professional contact → optional authorized deliverability check. Stop once the user’s useful route is present; extra enrichment is not automatically better. Every stage consumes the shared budget.

Map actual outcomes to valid/invalid/risky/catch_all/unknown/not_checked. Syntax and MX evidence are not mailbox deliverability. A valid result can become stale, so retain validation date/provider. Catch-all is uncertain. Never use breach, dark-web, private home or skip-tracing Actors for B2B contact enrichment.

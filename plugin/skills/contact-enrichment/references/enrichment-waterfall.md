# Lead enrichment and email validation waterfall

Use the [source catalog](../../lead-engine/references/source-catalog.md), read live input and price before collection, and follow [what to do when an Actor is not enough](../../lead-engine/references/actor-failover.md) when a listed Actor cannot cover the task. Keep source, date and provider per field, and one budget for discovery, enrichment and validation.

## Enrich in useful stages

1. **Account identity:** official company/domain, location and business model. Resolve ambiguous brands, subsidiaries and branches before people lookups.
2. **Company evidence:** published industry, office geography, observed size/headcount, technology and initiative signals where the actual source supports them. Public homepage extraction does not establish revenue or licensed firmographics.
3. **Professional roles:** relevant current business roles and public professional profiles. Verify account/employer match; title is not purchasing authority.
4. **Business contact discovery:** official contact page, published role address or supported work-email lookup. Keep published, provider-found and inferred pattern candidates distinct.
5. **Email validation:** syntax/DNS/classification first where useful; a separately configured mailbox-verification route if required and authorized. Keep actual verdict and provider/tier/date, not just an Actor's success flag.
6. **Quality/export:** suppression, exact-grain deduplication, provenance, uncertain/conflicting facts and an email-ready subset. Valid deliverability does not authorize sending.

Stop once the user’s needed fields/contact path are adequately supported. Avoid paying multiple providers for already complete fields. If a provider reports no matching contact, record it; do not invent one. Merge later results with the rows already kept, with the actual source on each.

## Preferred provided routes and precise limits

| Listed Actor | Useful stage | Important boundary |
| --- | --- | --- |
| Company-by-domain, company finder/profile/details | Company identity and supported professional/account details | Inspect actual fields, dates and employer/entity matching. |
| `apollo-alternative` | Bounded public professional-role search by company/title/keywords | Not native Apollo licensed lead data, domain firmographics, funding filter or guaranteed verified email. |
| `snov-io-alternative` | Business emails published on company websites, each with its source page | The name is a comparison, not access to that vendor. |
| Contact-details, bulk-website-contact and appropriate public-contact routes | Public business contact discovery | Published/found email remains unverified deliverability until actually checked. |
| `email-address-validator` | Format, mail server, throwaway-domain and shared-inbox checks on supplied addresses | Read the live options. Basic checks cannot prove a mailbox accepts mail; a blocked probe is unknown. |

Exact names, required input and settings to leave alone are in the [source guides](../../lead-engine/references/source-catalog.md). They describe the input on the check date, not whether a source works today.

## Apollo, ZoomInfo and other actual providers

Support a named provider by analyzing an export the user supplies, with accurate attribution. No listed Actor has licensed Apollo, ZoomInfo or similar database access, and an Apify sign-in does not provide it.

Without an export, offer a clearly labeled alternative without claiming vendor affiliation, and get agreement before changing the source. Another publisher's Actor also needs the user's yes. Do not invent an endpoint, install a server, ask for vendor keys, or present a published or pattern-based email as mailbox-checked.

Apply this source-change gate to an exact required vendor source. When providers are examples or requested “where available,” use the suitable accurately attributed route without another confirmation solely for the alternative label. Preserve external IDs and richer provider details in a companion mapping when using the [canonical quality contract](../../lead-engine/references/record-contract.md).

## Validation output mapping

| Observed evidence | Canonical state / treatment |
| --- | --- |
| Invalid syntax or actual invalid provider verdict | `invalid`; excluded from email-ready files. |
| Syntax/DNS/MX passes without mailbox verdict | `unknown` or `not_checked` for deliverability; retain separate basic-check detail. |
| SMTP blocked/time-out/provider unavailable | `unknown`; disclose unprocessed/inconclusive coverage. |
| Catch-all or uncertain acceptance | `catch_all`; not automatically sendable. |
| Risk/disposable/role warnings requiring review | `risky` unless a more specific actual verdict applies; preserve reason. |
| Actual configured verifier reports mailbox valid | `valid` with exact-address validator evidence, provider and checked time; no guarantee of future delivery/consent. |

Use results of the actual source, not its marketing label. Do not flatten a provider's richer unknown/risky/catch-all outcomes into valid. Keep raw sensitive logs out of exports and redact unrelated data before retaining evidence.

A blocked SMTP attempt is inconclusive. Inspect the actual diagnostics before attributing it to a universal infrastructure rule; do not claim every cloud host blocks it. Verify live provider availability, batch limits, pricing and actual output. Avoid repeating the same blocked probe without evidence that conditions changed.

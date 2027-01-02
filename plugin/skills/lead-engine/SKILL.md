---
name: lead-engine
description: Plans B2B prospecting from an offer to an evidence-backed lead list by choosing a buyer segment, sources, discovery and enrichment steps. Use when the user wants clients, leads or a company search, including when a seller introduces their trade (web designer, video editor) and wants buyers. Cleanup, reports and resuming a known lead task have their own skills.
---

# VibeLeads Lead Engine

When a seller describes their website, product, service or trade, follow [seller intake](references/seller-intake.md) and the [seller methods](references/seller-methods.md) table. Live Actor calls use the user's own Apify CLI login (`Apify sign-in`) or an existing Apify connection.

Start with the user's requested result and available business context. Choose the shortest route below; a file report does not require connection onboarding, a new ICP, or a paid pilot. “Continue” needs a known prospecting task; if there is none, ask what to continue.

## First useful result

- **Offer or target unclear:** produce an editable segment, signal and exclusions using existing context. Ask only for information that changes the next dependent step.
- **Supplied list or saved dataset:** inspect its columns, map intentionally, preserve source IDs/use state, and produce a quality table or report. Use the [local data workflow](references/local-data-workflow.md) for repeatable mapping, paging and artifacts. No account or collection budget is needed for local files.
- **New company discovery:** select one segment and observable signal, explain sources and coverage, and prepare a small pilot. Read the [operating contract](references/operating-contract.md), [source access gate](references/access-safety.md), [contact-use gate](references/contact-use.md) and [connection guide](references/connection-guide.md) before a live start. Use the Actors in the [catalog](references/source-catalog.md), with the guides linked from [source-planning](../source-planning/SKILL.md); another publisher's Actor needs the user's yes first. Denied source access never permits a switch. Keep optional contact extraction explicitly disabled, including enabled provider defaults.
- **Named-account/contact enrichment:** reuse qualified companies, load the contact-use gate and the [company](references/sources/b2b-companies-and-contacts.md) or [contact](references/sources/public-contact-quality.md) guide, and fill only requested permitted fields. Quality and a public address never establish permission to message.
- **Resume:** follow [session-continuity](../session-continuity/SKILL.md), reconcile the exact run/checkpoint, then resume only missing pages or fields. A timed-out start has an unknown outcome: read back before any new start. Reading an existing run starts no collection and does not renew spending authority.

## Essential decisions

Reuse current intent, accepted corrections and applicable authorization. A requested count is not a spending allowance. Before paid work verify current exact source/build/schema, access, actual pricing and supported controls; record cumulative charges/reservations rather than resetting them on retry. Unsupported tools or caps mean a useful plan/import result and a concrete setup step, not an unlimited run.

Use evidence to judge fit/problem/timing; do not invent rows, validation or dates. Preserve diagnostics, ambiguous identities, duplicates, opt-outs and field provenance using the [record contract](references/record-contract.md). Complete source execution, complete paging and useful lead coverage are separate states. Partial data stays partial.

Keep keys in secure host/account configuration. Stop at research, reports and human-review outreach drafts; no sending, audience uploads, tracking or installation-triggered jobs. Read detailed [prospecting framework](references/prospecting-framework.md) for scoring/design questions, [what to do when an Actor is not enough](references/actor-failover.md) only when needed, and the brief, feedback and schedule guides at those stages. Activate recurring work only for an actual scheduling request with supported tools and scope.

## Stage routing

| Need | Resource |
| --- | --- |
| Business onboarding/context | [business-context](../business-context/SKILL.md) |
| Choose next best research action | [adaptive-prospecting](../adaptive-prospecting/SKILL.md) |
| Adjust targeting from the user's feedback | [feedback-learning](../feedback-learning/SKILL.md) |
| Resume an earlier prospecting task | [session-continuity](../session-continuity/SKILL.md) |
| Recurring research/reviews | [scheduled-prospecting](../scheduled-prospecting/SKILL.md) |
| Visual brief/session comparison | [lead-reporting](../lead-reporting/SKILL.md) |
| Offer/ICP unclear | [ideal-customer-profile](../ideal-customer-profile/SKILL.md) |
| Source or coverage question | [source-planning](../source-planning/SKILL.md) |
| Local firms | [local-business-prospecting](../local-business-prospecting/SKILL.md) |
| Company database/decision makers | [b2b-prospecting](../b2b-prospecting/SKILL.md) |
| Startups/launches | [startup-prospecting](../startup-prospecting/SKILL.md) |
| Jobs/hiring | [hiring-signals](../hiring-signals/SKILL.md) |
| Public problems | [community-intent](../community-intent/SKILL.md) |
| Reviews/switching | [review-opportunities](../review-opportunities/SKILL.md) |
| Ads/technology | [competitive-signals](../competitive-signals/SKILL.md) |
| Sellers/suppliers/tenders | [commerce-prospecting](../commerce-prospecting/SKILL.md) |
| Partners/events | [partnership-prospecting](../partnership-prospecting/SKILL.md) |
| Creator businesses | [creator-prospecting](../creator-prospecting/SKILL.md) |
| Company enrichment | [company-enrichment](../company-enrichment/SKILL.md) |
| Email validation | [email-validation](../email-validation/SKILL.md) |
| Contacts | [contact-enrichment](../contact-enrichment/SKILL.md) |
| Deep research | [account-research](../account-research/SKILL.md) |
| Clean/export | [lead-list-quality](../lead-list-quality/SKILL.md) |
| Draft outreach | [outreach-drafting](../outreach-drafting/SKILL.md) |
| CRM handoff/experiment | [pipeline-handoff](../pipeline-handoff/SKILL.md) |

## Deliverable

Editable ICP/search brief, source coverage and collection state, ranked lead sheet, review/exclusion reasons, dates and source links, actual count/cost when known, and a concrete next action. If no data access is present, deliver the plan or imported-file result explicitly labeled; do not invent leads.

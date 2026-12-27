---
name: email-validation
description: Checks a supplied business email list for format, mail server, throwaway-domain, shared-inbox and typo problems, and keeps unconfirmed addresses separate. Use to clean an email list or check contact-list quality before export. A mailbox-level verdict needs the user's own verifier results.
---

# Email Validation

Apply the [shared operating contract](../lead-engine/references/operating-contract.md), read the [enrichment waterfall](../contact-enrichment/references/enrichment-waterfall.md) and preserve the [record contract](../lead-engine/references/record-contract.md).

Actor names, required input and settings to leave alone are in the source guide: [public contact quality](../lead-engine/references/sources/public-contact-quality.md). Read the live input before a run.

1. Start with relevant business addresses and provenance. Normalize exact email strings, deduplicate and apply suppression before paid validation. Discovery or a pattern guess is not a validation result.
2. Use the listed `email-address-validator`. Read its live input, batch limit, options and price first. It checks format, mail servers, throwaway domains and shared inboxes; optional extra checks and their charges must fit the agreed budget.
3. Keep basic checks apart from a mailbox check. Format and mail-server results do not prove that a mailbox accepts mail. A mail-server probe from the cloud can be blocked, which means unknown. A completed run is not itself a valid verdict. With the listed validator alone, addresses that pass stay `unknown`, so say that the email-ready file is empty until the user supplies results from a mailbox verifier.
4. If the validator is unavailable, fails or cannot give the check the user needs, keep the unprocessed addresses and say so. An Actor from another publisher runs only after the user says yes to that exact Actor ([how to ask](../lead-engine/references/actor-failover.md)). Validate only what is missing and record the provider, date and outcome. Never upgrade an uncertain result because a later run finished.
5. Map valid/invalid/risky/catch_all/unknown/not_checked from actual observed semantics. Save validator evidence matched to the exact address for `valid`; it remains a point-in-time check, not a guarantee of delivery, ownership, employment or consent. Unknown/catch-all/risky addresses remain outside the email-ready export. Report stale results and suggest revalidation only within authorization.

Deliver per-address status and reason, check type/tier/provider, checked time and run/evidence reference; summary counts, unprocessed items, cost/remaining budget, and a separately filtered email-ready file when requested. No messages are sent and no mailbox probe is represented as an outreach email.

Keep richer verification details in the companion mapping described in the record contract when applying the quality rules. Canonical evidence supports classification but does not retain arbitrary provider/tier/reason/run fields. Do not omit these details from the final validation handoff.

Blocked SMTP without another actual verdict is `unknown`; do not relabel it catch-all/risky. Do not recommend sending unverified addresses for warmup or manual tests as a validation workaround. Use only actual email counts; company-row counts are not email denominators. Preserve missing provider/tier as unknown rather than inventing them from check names.

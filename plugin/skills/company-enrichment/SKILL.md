---
name: company-enrichment
description: Fills missing company fields in a named B2B account list using source-backed business details. Use for account enrichment or an exact Apollo/ZoomInfo source request; separate contact enrichment and mailbox validation stages.
---

# Company Enrichment

Apply the [shared operating contract](../lead-engine/references/operating-contract.md) and read the [enrichment waterfall](../contact-enrichment/references/enrichment-waterfall.md).

Actor names, required input and settings to leave alone are in the source guide: [b2b companies and contacts](../lead-engine/references/sources/b2b-companies-and-contacts.md). Read the live input before a run.

1. Inspect the imported/discovered account or contact grain. Resolve the official company/domain and preserve external record IDs. Establish which missing fields matter: industry, size, geography, website/technology, relevant roles or public business contact paths. Unknown facts remain unknown.
2. Use the listed Actors whose live input and output cover those fields. Company, domain and profile routes answer different questions; read the live input before mapping. A company-enrichment Actor is not necessarily a people finder or mailbox validator.
3. If no listed Actor covers the field, or one fails, say so. An Actor from another publisher runs only after the user says yes to that exact Actor ([how to ask](../lead-engine/references/actor-failover.md)). Apollo or ZoomInfo by name needs a user export or agreement to an alternative, which must be labeled with its actual public source.
4. Run the minimum useful waterfall within the shared budget. Apply suppression and deduplication before billable lookups. Retain existing strong facts; fill missing fields and flag conflicts instead of overwriting them silently. Settle partial or failed stages before trying another Actor.
5. Route address discovery to contact-enrichment and deliverability to email-validation. No company/profile/source-confidence score proves mailbox deliverability or purchasing authority.

Deliver enriched records plus field-level source/date/provider, original identity, unresolved fields, conflicts, contact status and actual stage charges when known. Report how many records were enhanced and which Actor supplied each field. Do not manufacture headcount, revenue or job authority to fill a column.

For quality checks, follow the [record contract](../lead-engine/references/record-contract.md): preserve original external IDs and richer enrichment details in a companion mapping or custom export before normalization. Canonical rows drop unsupported fields; include the mapping in the final handoff.

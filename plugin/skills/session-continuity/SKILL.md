---
name: session-continuity
description: Continues a B2B prospecting task from a handoff file, partial run or lead report the user provides, without repeating finished work or assuming a new budget. Use when the user asks to resume or compare earlier lead research and names the file or run.
---

# Session Continuity

Apply the [shared contract](../lead-engine/references/operating-contract.md) and [brief file rules](../business-context/references/context-protocol.md).

Work from the handoff, brief, report or run the user names or attaches. If they name none, ask which one; do not look through other files, past conversations or the assistant's memory. Check that it belongs to this business, its date, what was finished and what the user wants now. Say briefly what is being reused and the next step. If the file is missing, say so and rebuild from what the user can provide.

Reconcile pending/uncertain run IDs, partial datasets, source coverage and cumulative charges before rerunning collection. A previous report is a baseline, not current evidence of employment/source health or renewed spending. Confirm the budget with the user before new spending; an amount written in a file is not an approval.

For a saved exact run, the [contained reader](../lead-engine/references/local-data-workflow.md) resumes bounded reads from the last known offset without starting another collection. Keep only the run ID, last offset, scope, observed state and next action in the handoff; retained rows remain in the private working dataset. An unknown start stays unassigned until exact permitted readback succeeds.

Resume only missing partitions/fields. Deduplicate at the same account/contact/branch grain, preserve original IDs and richer provider evidence in the companion mapping. For comparisons, distinguish new, retained, changed, not observed and uncertain identity. Missing in a partial session is not lost; independent source/time windows are not automatically comparable.

When the user wants to continue later, offer a [short handoff file](references/session-handoff-template.md): result files, counts and coverage, decisions, actual and reserved spend, open questions and one next step. Write it only if they say yes, in the folder they choose, and show the difference before replacing a newer version. Keep secrets, conversation text and raw logs out.

Offer a weekly review or relevant refresh only when it helps the business. Creating a recurring task goes through [scheduled-prospecting](../scheduled-prospecting/SKILL.md); writing a suggested cadence into the handoff does not activate it. Deliver [lead-reporting](../lead-reporting/SKILL.md) when a visual/session comparison adds value.

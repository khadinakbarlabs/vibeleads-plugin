# Local data workflow and existing-run reading

Read this for importing a CSV/JSON lead list, mapping a saved dataset, or resuming reads of a known run. The assistant does this work with the host's own file tools; nothing here is a server, sender, scheduler or paid collection service. No local analysis needs a login, priced pilot or global tool installation.

## Operation choice

| Requested work | Steps | Result and acceptance |
| --- | --- | --- |
| Clean/map a supplied list | Prepare (below) | Canonical rows, companion IDs/provenance, suppression, quality buckets and a private report; every quality row joins its source by `record_id`. |
| Read an already-created exact run | Read (below) | Actor/build/dataset readback, bounded unfiltered pages, last offset and partial/complete state. No run starts, aborts or resurrections. |
| Resume a partial read | Read from the last known offset | Continue from that raw offset with the same run identity and output limit. |
| Reconcile a start timeout | Look up the run | No replay; associate a run only after exact Actor/build readback. If no matching run is established, the outcome stays unknown. |

## Prepare: deliberate mapping

1. Inspect actual columns and sample rows before selecting fields. CSV values stay strings. Strings such as `"yes"` do not become verified fit; set the `fit`/`problem`/`timing` booleans only after checking evidence.
2. Write a mapping that names the source path for each canonical field (see the [record contract](record-contract.md)). Example, adapted to the actual source:

```json
{
  "source_id": "reviewed-import",
  "grain": "account",
  "fields": {"company": "/name", "domain": "/website", "location": "/city"},
  "provider_id": "/id",
  "details": {"crm_id": "/crm/id", "use_basis": "/use_basis", "consent_state": "/consent_state"},
  "opt_out": "/opt_out"
}
```

3. When the user has asked for files, create them in a new folder of their choosing (never inside the plugin). The full set is `canonical.json` (canonical rows with a `record_id` each), `companion.json` (record_id, original IDs, selected details, source row number, observation time, opt-out, missing fields, exact-key conflicts), `suppression.json` (`domains`, `emails`), `quality.json` (buckets per the record contract) and the report files from [lead-reporting](../../lead-reporting/SKILL.md). Do not overwrite existing files.
4. Drop credential-like keys and credential-bearing URLs while mapping. Review details for unnecessary private information.
5. Explicit boolean opt-outs become disqualifiers plus domain/email suppression. Non-boolean opt-out states are held for review. Suppression wins over score. Missing use basis/consent stays unknown. `record_id` is a join key, not verified identity or permission to send. Duplicate/ambiguous rows stay attributable; conflicting exact-key facts are listed, not merged. Never join by source row number after sorting/deduplication.
6. Coverage for an ordinary import is **NOT_REPORTED**; processing a file does not prove fresh collection or complete coverage. Summary/error rows are excluded and keep coverage partial until reviewed. Open the finished report through the host's artifact tool and inspect review/exclusion reasons.

## Read an existing run

Paid starts stay in the [connection guide](connection-guide.md). Reading uses only read-only CLI commands after the user has run `Apify sign-in`; check current CLI help first. Never inspect a credential file or print a token.

```sh
Apify run status info EXACT_RUN_ID --json
Apify dataset results get-items EXACT_DATASET_ID --format json --limit 100 --offset 0
```

1. Confirm the run's Actor and build match the exact verified IDs. Use exact IDs, not friendly titles.
2. Track the state in the conversation: run/Actor/build/dataset IDs, observed status and item count, record limit, raw offset cursor, rows read so far, and one next action. If the read may continue in another session, offer to save this state as a small file, and write it only on a yes.
3. Page in ascending order without filters or skipping empty rows. Advance the offset by the raw number of rows returned; filter diagnostics later. Keep pages to 100–500 rows and stop at the authorized record limit.
4. States: a short or empty page that disagrees with the observed count is partial, not exhausted. A record-limit stop is partial. Running, failed, aborted and timed-out runs stay partial even if every current row was read. A succeeded run with zero rows is only provisionally empty until source summaries/errors are reviewed. Report platform usage separately; do not infer Actor charges or remaining authorization.
5. Resume from the last offset with the same run identity and limit. Never reset the cursor to hide a conflict.
6. For an ambiguous start, record the outcome as unknown with no run ID. Attach a run only after readback finds the exact matching Actor/build/time; otherwise stay unknown. Denied or rate-limited reads keep earlier pages and pause; they never trigger proxy, identity or publisher switching.
7. Then run Prepare on the saved rows to build the canonical files and report.

No saved state renews a budget or activates a schedule.

References: [dataset raw paging](https://docs.apify.com/api/v2/dataset-items-get), [official CLI](https://docs.apify.com/cli/docs/reference), [run charge controls](https://docs.apify.com/api/v2/actors-runs-post).

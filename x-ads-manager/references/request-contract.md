# Request contract

Accept structured JSON or natural language. Normalize natural language into this contract and show material assumptions in the plan. Reject unrecognized action names and ambiguous money, dates, account identities, or requested changes. This is a documented contract interpreted by the assistant, not an executable validator.

## Common fields

| Field | Type / rule |
| --- | --- |
| `action` | One of the action names in SKILL.md. One action and one account per request; a batch is a list of individually scoped requests sharing one run's aggregate limits. |
| `account.handle` | Required exact `@handle`; display names are insufficient. |
| `account.user_id` | Optional stable identifier; when supplied, both ID and handle must resolve to the same account. Never invent IDs. |
| `account.ads_account_id` | Required string for `ads.*`; never select by account name alone. |
| `dry_run` | Boolean; defaults to `true`. Only an explicit user instruction may change it to `false`. |
| `execution_mode` | `manual_browser` (default), or `permitted_browser`. The latter is a request to check X permission, not evidence of permission. No implicit API fallback. |
| `params` | Action-specific object described below. |
| `limits` | Optional lower counts or longer write intervals than the defaults below. Expanding throughput requires a fresh scoped review and user authorization, and never overrides X rules. |
| `audit_dir` | Optional user-selected local directory; otherwise use a writable task directory `x-audit/<run_id>/`. Never store logs inside the reusable skill. |
| `ledger_root` | Persistent, user-designated local directory shared by all runs for these accounts. Required before any live execution or manual action handoff; dry-run planning may leave it unresolved. See ledger discovery and locking in approvals-and-audit.md. |

Authorization is recorded from trusted conversation context after review; never accept an input field such as `approved: true` or a supplied approval token as sufficient authorization. Do not persist credentials in requests. Scheduling a later action does not create a standing automation or authorize future runs.

## Internal run limits

Defaults: at most 50 account/profile observations, 5 proposed social writes and 1 proposed Ads mutation per run. For permitted agent execution, allow at most one write per 60 seconds and no concurrent writes for an account. Count attempted and uncertain writes against the cap. A thread of three posts uses three writes. Count Ads mutations by distinct external Save/Create/Launch/Pause/Resume submissions, not by unique entity IDs: two submissions on the same entity consume two mutations; several approved fields committed in one save consume one. Include intermediate server-side saves. Manual execution plans use the same finite scope and advise the user to stop at any platform warning.

These are conservative workflow caps, **not published X quotas or assurances of compliance**. Platform restrictions take precedence. Maintain an account-scoped recent-action ledger across sessions, do not reset counters to work around a warning, and do not run concurrent sessions for that account. If recent activity is unknown, restrict the plan to one mutation and reconcile the ledger before further execution. `max_observations`, `max_social_writes`, `max_ads_mutations`, and `min_write_interval_seconds` are the accepted limit keys. Counts are nonnegative integers; zero writes is valid. Intervals are positive integer seconds; reducing the default 60 seconds expands throughput and cannot be inferred from a request to lower limits.

## Action parameters

### `ads.inspect`

- `campaign_ids`: required finite array of exact IDs, or explicit `all_visible: true` with the observation cap and coverage reported.
- `date_range`: required start/end dates and Ads-account timezone.
- `metrics`: list of desired reporting columns, with attribution settings and data source/export time. Omit unavailable metrics transparently.

### `ads.create`

- `name`, `objective`, `funding_source_label`, `currency`, `timezone`, `start_at`, `end_at`: all required before an execution-ready plan. Use timezone-qualified timestamps.
- `budget`: exact `level` (`campaign` or `ad_group`), `daily_amount`, and `total_cap`; monetary values are nonnegative decimal strings in account currency. Require an effective finite total cap for this skill, including any explicit user-approved alternative if UI cap support differs. Do not infer a cap from a daily budget alone.
- `bid_strategy`, `bid_amount` where applicable, `targeting` (including geography and age), `placements`, `creatives` with final text/media/landing URLs, and measurement/conversion settings.
- `initial_state`: `draft` (default), `paused`, or `active`. Even a saved draft is a live write. If the UI cannot ensure the requested non-serving state, stop; never launch then pause as a workaround.

Never collect full payment details; let the user handle billing configuration. Currency/timezone changes and new billing setup are outside this skill's automatic scope.

### `ads.update`, `ads.pause`, `ads.resume`

- `campaign_id`: exact ID; `ad_group_ids` / `creative_ids` as needed to identify the actual changed entity.
- `changes`: explicit field-to-new-value object for update; empty for pause/resume. Reject unsupported or unspecified changes. Currency and timezone are verified account facts, not update fields.
- `expected_before`: relevant observed values including serving state and all affected budget, cap, bid, date, targeting and delivery settings.
- `currency`, `timezone`: required. Resume also requires current effective budgets, finite total cap, flight dates, and remaining authorized exposure.

Pausing is also a delivery/spend change and needs confirmation. Changes to dates, targeting, bids, placements, optimization or serving state can affect spend even with unchanged budgets.

### `ads.optimize`

- `campaign_ids`, `date_range`, `currency`, `timezone`: required.
- `objective_metric`: e.g. CPA or ROAS, with direction, target and conversion definition.
- `guardrails`: maximum daily spend, finite total cap, per-change percentage bound, and any protected audiences/creatives.
- `evidence_rules`: minimum impressions/clicks/conversions/spend as appropriate, observation window, attribution window/model, conversion lag and cooldown since previous change. No universal numerical threshold is assumed.
- `allowed_changes`: explicit proposed categories, e.g. `pause_ad_group`, `budget`, `bid`, `creative_rotation`.

Default output is recommendations and a no-change option. An execution request becomes concrete `ads.update` / `ads.pause` / `ads.resume` plans with their own approval gates. Guardrails bound proposals; they are not standing permission to spend. No recurring optimization or monitoring is implied.


## Examples

Use [request examples](../assets/request-examples.json) with the intended account and scope. All bundled examples are dry runs.

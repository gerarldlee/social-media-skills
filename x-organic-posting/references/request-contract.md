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

### `post.create`

- `text`: final text, or a clear brief for local drafting. Drafted text needs final approval.
- `media`: optional list of local asset paths with alt text and rights/source notes. No upload during dry run.
- `publish_at`: optional ISO 8601 timestamp with offset, plus an IANA `timezone`; absent means proposed immediate publication. A past or inconsistent time blocks scheduling. Validate available scheduling options in the actual UI; do not promise unattended future execution.
- `thread`: optional ordered array of final post text/media objects instead of `text`. Approval covers the whole ordered thread; partial success stops the sequence for reconciliation.

### `reply.create`

- `target_url`: required exact `https://x.com/<handle>/status/<id>` URL; verify status ID and actual author, since the URL handle can be stale.
- `text`, `media`: as above; contextual source material must be available.
- `interaction_evidence`: source of the original exchange and, for any proposed automated reply, evidence of recipient opt-in and applicable X written approval. Follow current policy even if sender approves.


## Examples

Use [request examples](../assets/request-examples.json) with the intended account and scope. All bundled examples are dry runs.

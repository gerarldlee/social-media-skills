# X Ads workflows

## Account and financial facts

Verify exact social handle, Ads account ID, operator role, currency, account timezone, funding-source label, entity IDs and current serving state. A social login may control several Ads accounts; the visible campaign name is not an identity check. Never change billing country, currency, timezone or payment details as a setup shortcut.

Read the actual current UI hierarchy: campaign/ad-group budgets, campaign budget optimization, bids, caps and flight dates. A per-ad-group daily budget does not establish an aggregate account cap. Record unaffected active entities that contribute to exposure where visible; report incomplete visibility. Use decimal money in the account currency, never a bare `$`, floating-point approximations or silent currency conversion.

Before any Ads save, produce an exact entity-level before/after diff. Approval includes the Ads account ID, campaign/ad-group IDs, currency, daily budgets, total caps, bids, dates/timezone, targeting, placements, delivery state, funding source and number of changed entities. Show budget percentage change and remaining authorized exposure. Include reductions and pauses in this gate. A permitted-browser policy gate remains separate from user approval.

A finite total exposure ceiling and a finite end time must be explicit for serving under this skill. A daily budget alone cannot establish total authorized spend. If the UI cannot enforce the requested ceiling at an effective level, stop launch/resume and present the limitation; do not invent a hard cap or rely on a future manual pause. Explain that pausing is not a refund or guarantee against already-incurred or delayed charges.

## Create

Prepare objective, final creatives/landing pages, measurement, audience and exclusions, schedule, budgets/caps and bids. Check current Ads eligibility and the policies for the actual product, geography and audience. Do not guess preauthorization, tracking consent or a restricted-category approval. Missing requirements permit a local plan, not launch.

Default creation intent is a draft. In dry run, everything stays local. In a non-dry run, even saving a server-side draft needs the reviewed creation plan approved. Inspect which button saves, publishes or launches in the actual UI. A requested paused/draft state must be preserved at every stage; if creation can immediately serve, block that route until the user reviews an active-launch plan.

Verify the resulting campaign ID and saved values. Report `draft`, `paused`, `pending_review`, `rejected`, `active` or another observed state; a successful save or launch request is not proof of active delivery. Record review blockers and avoid repeated submissions to bypass rejection.

## Inspect and manage

For inspection, capture reporting dates, account timezone, currency, attribution window/model, export time, metric definitions and included entity IDs. Distinguish no data from zero performance and unavailable permissions from empty campaigns. Inspect never writes.

For updates, compare the observed state to `expected_before` immediately before saving or handoff. If another operator changed it, regenerate the diff and renew affected approval. Never apply a percentage change to a newly observed base without review.

For pause/resume, specify exact object scope; pausing an ad group is not pausing the campaign or account. Resuming requires rechecking caps, remaining spend authorization, flight dates, creative review and overlapping campaigns. An instruction to optimize does not itself authorize pause, resume or any save.

For combined changes such as extending a flight and resuming, use one `ads.update` plan with exact date and serving-state changes if the actual UI supports one commit. That is one mutation. If the UI requires separate saves, represent an ordered batch of update/resume requests, count each submission toward the run's aggregate limit, and obtain approval for the concrete whole sequence. The second operation depends on verification of the first; partial or uncertain results stop the sequence. Do not count repeated saves on the same campaign as one mutation or silently exceed the default limit of one.

## Optimize

1. Establish the business objective and comparable windows, accounting for attribution delay, spend maturity, tracking changes, audience and previous edits. With missing thresholds, lag assumptions or sample size, report what evidence is missing and recommend holding.
2. Calculate relevant measures only with valid denominators: CTR = clicks/impressions; CPC = spend/clicks; CPM = 1000 × spend/impressions; CPA = spend/attributed conversions; ROAS = attributed revenue/spend. Zero denominators produce `undefined`, not zero or infinity. Match conversion and revenue definitions to the export. Do not compare incompatible currencies or attribution settings.
3. Propose a bounded change with evidence, uncertainty, expected tradeoff, observation window and no-change alternative. One good day alone does not demonstrate a stable gain. Do not promise improved results or spend to create a statistically convenient sample without permission.
4. Turn each accepted recommendation into an exact update/pause/resume plan. Confirm every change affecting budget, bids, flight dates, targeting, placements, creative delivery, optimization settings or activation. A guardrail or a prior campaign budget is not blanket execution approval.
5. Record verified saved values, initial result and proposed reevaluation time. Do not create an automation, maintain an unattended feedback loop, or make more changes when the evaluation window has not elapsed. Later monitoring or further edits require a new user request or separately authorized workflow.

## Uncertain saves

After a timed-out Save/Launch, mark that attempt `unknown`, freeze related writes and reconcile with the actual entity state. If the new values are observed, mark verified without submitting again. If absence of the write is conclusively established, a retry is a fresh recorded attempt within limits and any still-valid approval; otherwise stop. Restoration of prior budgets/state is another spend change and requires its own approved diff. Never delete a campaign as rollback.

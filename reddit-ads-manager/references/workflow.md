# Ads financial controls and management

## Build and verify exposure

Inspect the actual campaign/child/ad hierarchy and current budget allocation. Show before/after daily exposure, finite total cap, spend already incurred, remaining allowance, start/end time and every targeted entity's delivery state. Identify whether the cap is lifetime-total or remaining-from-now; never enter the remaining allowance into a cumulative cap field. Include existing spend when determining a cumulative cap. Shared account limits may be consumed by other campaigns; do not reset or alter them without an approved account-wide plan. If spend is delayed or unknown, disclose uncertainty and stop exposure-increasing changes until a safe bound is established.

Use a verified platform-enforced lifetime budget or effective spending-limit control covering all affected serving entities. If the requested ceiling cannot be enforced, block launch/resume/increases; offer a local alternative plan. Daily budget times days and a promise to pause later are not substitutes. Do not raise budgets to meet platform minimums without approval. Separate delivery budget from taxes, fees, outstanding charges and billing thresholds; a delivery cap is not a guarantee of the final invoice. Pausing stops future delivery as supported; it does not refund incurred or delayed charges.

## Prepare and commit

1. Confirm account facts, permissions, eligibility, product/geography policy requirements and tracking/privacy requirements. Missing restricted-category or audience authorization blocks affected delivery. Prepare exact objective, creatives, rights, landing URLs, audience exclusions, measurement, bids, placements, dates and spending controls locally.
2. Produce an entity-level before/after diff, including default targeting expansion, automated budget allocation, creative enhancements, tracking and cross-platform delivery. Show percentage budget changes and all intermediate saves. Settings that can change delivery need approval even when the budget stays constant.
3. In a non-dry run, verify approved material and requested initial state before entering an autosaving editor or uploading creative. Save a remote draft only with approval. If the UI cannot preserve draft/paused throughout creation, stop that route; never launch then pause to simulate a draft.
4. Before each Save/Publish/Launch/Resume, recheck account, expected-before, budgets/caps, end time and limits. If UI behavior requires more submissions than planned, stop for a revised finite sequence. A second save on the same object is another submission.
5. Verify each saved entity's ID, actual settings and review/delivery state. Record `draft`, `paused`, `pending_review`, `rejected`, `scheduled`, `active` or the observed state. A publish request, approval or green campaign toggle does not prove impressions are serving. Stop on rejection instead of repeatedly resubmitting or evading review.

## Analyze and recommend

Match date windows, account currency/timezone, attribution model/window and conversion definitions; account for conversion lag, learning phase, tracking changes and prior edits. Sparse or incompatible observations support a hold recommendation, not confident causal claims. Calculate only with valid denominators: CTR = clicks/impressions; CPC = spend/clicks; CPM = 1000*spend/impressions; CPA = spend/attributed conversions; ROAS = attributed revenue/spend. A zero denominator is undefined; missing values are not zero. Do not combine currencies or compare incompatible attribution windows.

Recommend bounded changes with evidence, uncertainty, tradeoffs, no-change alternative and an observation window. “Optimize” and guardrails do not authorize a save. Apply accepted changes only through the approval and audit workflow. A proposed later review is not an automation or unattended feedback loop. Any timed-out submission freezes related writes until reconciled; rollback is another approved change.

## Reddit Ads Manager steps

Confirm `ads.reddit.com` account ID and role, advertiser/funding context, currency/timezone and the Reddit username or business identity displayed on the promoted creative. Campaign names and logged-in usernames do not uniquely identify the Ads account.

Inspect campaign → ad group → ad. Select the approved objective and creation mode; if a simplified flow hides necessary caps, dates, placements or targeting, use a supported detailed flow or stop for a revised plan. Do not assume a generated website-based ad has approved wording or assets.

At ad-group level verify audience targeting and exclusions, geography, device/placement options, optimization and conversion/pixel event, bid strategy, daily versus lifetime budget and finite schedule. Community targeting describes an ad audience option; it neither posts an organic submission into that subreddit nor grants moderator endorsement. Do not treat targeted community names as creative claims of affiliation.

At ad level verify promoted format, title/body/media, display identity, CTA/destination/tracking URL and comment settings. Existing post or partnership use requires the correct post ID and rights; organic approval is not paid-use approval. Review policies for the product, destination, audience and geography before delivery.

Sum independent ad-group exposure and verify effective total cap coverage; several daily budgets do not form a campaign-wide lifetime cap. Confirm budget and timezone behavior from current official help/UI rather than remembered Reddit controls. If no cap can cover the approved exposure, keep serving disabled and present a local alternative.

Record each resulting ID, saved budget/dates/targeting and campaign/ad-group/ad statuses separately. Submission for review, approval, active delivery and billing are different states. Rejections are blockers to resolve, not instructions to duplicate campaigns.

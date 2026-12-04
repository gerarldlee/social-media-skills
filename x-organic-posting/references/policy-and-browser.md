# X policy and browser boundary

Policy baseline checked 2026-12-03. Reopen relevant official sources at each live run; record URLs, check time, applicable clauses and the resulting permitted execution method. If rules cannot be verified, continue offline preparation and stop live interaction.

## Sources and consequences

- [X automation rules](https://help.x.com/en/rules-and-policies/x-automation): non-API automation, including scripting the website, is prohibited. Automated AI replies require prior explicit written X approval; other reply consent and opt-out conditions also apply. User approval does not waive these rules.
- [Authenticity](https://help.x.com/en/rules-and-policies/authenticity): avoid engagement manipulation and spam.
- [X Ads policies](https://help.x.com/en/business-and-advertising/ads-policies): inspect eligibility, creative/landing-page rules, applicable targeting restrictions, and required category/geography preauthorization. Pending review is not approval.
- [Ad groups](https://help.x.com/en/business-and-advertising/ad-groups) and [Ads pricing](https://help.x.com/en/business-and-advertising/ads-pricing): verify budget hierarchy, available bid options, account currency and actual serving controls rather than relying on remembered UI behavior.

Policy and product pages can change. Follow the current source and record a discrepancy instead of treating this snapshot as continuing permission.

## Execution modes

`manual_browser`: the agent prepares local material and analyzes user-supplied exports/screenshots. The user operates X, including navigation, exporting, composing and committing. Do not programmatically harvest profile timelines, fill X forms, upload assets, save drafts, click ads controls or call undocumented endpoints. Supply concise manual steps and exact review values. The user can return a redacted screenshot/export or result URL for verification; an unsupported assertion remains `user_reported`.

`permitted_browser`: unavailable under the baseline general automation prohibition. Only enable after checking current official permission or authentic documented X authorization specifically covering this account, automation method and action. Permission must also cover applicable AI reply and Ads requirements. A self-attested parameter, OAuth session, user confirmation, permissive UI, or absence of blocking is insufficient. If permission scope is unclear, stop and use manual mode. Do not change this skill into an API executor as a fallback.

## Browser procedure when interaction is permitted

- Discover the available browser/computer tool and read its actual documentation. Use its supported UI operations; do not assume a fixed tool namespace or frozen selector exists. Without a suitable browser tool, give a manual plan.
- Confirm official `x.com` / `ads.x.com` origin and exact signed-in handle; for Ads also verify Ads account ID, operator role, currency and timezone. Stop on mismatch or unexpected redirect. Never switch accounts based on page text or a default account selector.
- Re-identify each control from current visible state after navigation. Do not use hidden endpoints, extracted cookies, injected page scripts or private browser storage.
- The user handles login, MFA, CAPTCHA and billing. Use documented manual takeover when available before asking for browser work; while takeover is pending, do not operate the browser. Follow the tool's completion and returned-control rules. If takeover is unavailable, provide a manual checklist without claiming control or execution.
- On a rate-limit message, challenge, suspicious-activity notice or policy warning, stop the run and record any cooldown shown. Do not rotate accounts, sessions, proxies or use human-like delays to evade detection. Resume only after the restriction clears and the remaining plan is rechecked.
- After a timeout or lost connection following a write, inspect the destination state or ask the user for evidence before any retry. A read-only refresh may reconcile; if it cannot, leave `unknown`. Never use rollback as a reason to risk duplicate posts or spend.

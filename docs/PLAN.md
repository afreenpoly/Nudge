# Delivery by 15 January 2027

One builder, one owner and a shared synthetic Demo. Calendar targets below
are planning assumptions. Available hours are unknown. The [interview](UNDERSTAND.md)
makes the first acceptance check a daily decision, including on quiet days.

| Window (India) | Work in dependency order | Exit test |
| --- | --- | --- |
| Dec 17–23 | M0–3 evidence, rules and boundaries. M4 database and transitions. M4b single-container skeleton. | Empty database upgrades, fake record moves once, hosted health responds without exposing records. |
| Dec 24–30 | M5 calendar and task states. M6 isolation and auth. M7 local and optional JD paths. M8 daily review and board. | Move, review, snooze and skip with no model key, including on mobile. Demo cannot access owner records. |
| Dec 31–Jan 6 | M9 forms, settings and stats. M10 failure and browser checks. M11 rollout. M12 logging. M13 CI and scheduled jobs. | Green main, working public Demo, authenticated heartbeat. Start observation by Jan 7. |
| Jan 7–13 | Record seven days of real use, inspect scheduled runs, compare daily decisions with existing table. | Dated observations, actual counts, cold start notes and unresolved defects. |
| Jan 14–15 | M14 rehearse recovery, verify links and screenshots, publish runnable release and submit. | Fresh browser, clean install from tag, evidence and public links verified. |

## Scope and trade-offs

Deliver manual applications, stage history, deterministic reminders, Today,
Board, detail, settings, weekly stats, JD explanation and copyable drafts.
No job fetching, mailbox or social integrations, signup, payments, extensions,
native mobile app or extra smart features. Email deferred to ADR 0001 review.
If behind, use move buttons, local extraction and built-in diagnostics first.
Skip optional integrations before cutting any acceptance check.

| Risk | Response and decision point |
| --- | --- |
| Existing table is quicker | Run the matched trials in the interview doc. Report a negative result if it wins. |
| Accounts or card checks block hosting | Try free, cardless resources only. Keep local Compose runnable. Never claim local as live. |
| Cold starts, limited build and compute budgets | Follow [provider budgets](DEPLOY.md). Avoid keepalive pings. Allow wake time before checks. |
| Public misuse or leaked records | Gate APIs before publishing, scope by workspace, cap Demo, reset nightly. Exercise denial paths. |
| Late deployment | Record the shorter observation window honestly. Never extrapolate uptime. |
| Bad model output or quota | Reject invalid structure, compute overlap locally, keep fallback usable. |

## Completion contract

Each module requires focused changes, applicable lint, tests and build, a reviewed
diff, evidence and a verified push. Tag completed stages only. Target at least
85% core backend coverage and one real browser flow. Before submission verify
all eight entries and tags, public repo, live Demo, successful scheduled run,
recovery in 30 minutes, runnable v1.0.0 bundle and privacy review. Keep
untested targets separate from measured results.

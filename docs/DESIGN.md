# Behavior and contracts

## Decisions

- ADR 0001 revisited. Keep Today and the authenticated daily count. Runner SMTP
  would place mailbox credentials in CI. An HTTPS mail service adds a data
  processor and a new quota. Defer both. No outreach or digest mail.
- ADR 0002. Flask serves one Vite bundle. One origin avoids cross-site cookies
  and a second service. React Router handles navigation. SQLAlchemy with
  versioned migrations supports SQLite locally and persistent Postgres on Neon.
- ADR 0003. Scheduled Actions post with a separate token to wake the container.
  Delayed calls never determine whether Today shows a task.
- ADR 0004. Prefer local JD rules for availability. With a key, try Groq
  behind an adapter. Treat text as data, validate shape, bound time and compute
  overlap locally. Never auto-apply or send drafts.

## State and time

Saved → Applied → Screening → Interview → Offer is typical. Any distinct
status is permitted for corrections, including reopening Rejected or Ghosted.
A repeated move is a no-op. Each real change writes one event and retires
open tasks as skipped, preserving history. A skipped first nudge leaves
the second scheduled. Snoozing changes the due date. Date-only fields use
the configured local calendar (Asia/Kolkata by default). Event times are UTC.

| Destination | Anchor | New tasks and default offsets |
| --- | --- | --- |
| Saved, Rejected, Ghosted | none | none |
| Applied | applied date, including backdated entries | nudge 7, second_nudge 14, ghost_check 21 |
| Screening, Interview | interview date or transition day if omitted | thank_you 1, check_in 5 weekdays excluding weekends |
| Offer | transition day | offer_deadline 2 |

Use calendar days unless marked. Overrides apply on the next transition.
One task per kind per event. Today shows pending and snoozed items through
day +7 and active records unchanged for the stale interval. Updates to
application details count as activity. Never infer rejection from silence.

## HTTP

Same-origin JSON under /api. Errors use {"error":{"code":"…","message":"…"}}.
IDs are integers. Login and Demo set a signed session. Missing session gives
401, wrong workspace 404, malformed input 400 and throttling 429.

| Method and path | Request → response |
| --- | --- |
| POST /login, /demo, /logout and GET /session | password for login → current workspace |
| GET or POST /applications | list or create from company, role and optional details |
| GET, PATCH, DELETE /applications/{id} | detail with history, partial edit, delete |
| POST /applications/{id}/move | status, optional applied_date or interview_date → updated record |
| GET /today | overdue, today, upcoming, stale |
| POST /followups/{id}/{done,skip,snooze} | snooze accepts days → updated item |
| GET and PUT /settings | skill names and rule days scoped to workspace |
| POST /jd/analyze | text up to 12,000 characters → fields, skills, class, reasons, score, draft and path |
| GET /stats | seven local calendar days and source cohorts |
| POST /internal/daily-digest, /internal/demo-reset | X-Cron-Token → counts |
| GET /metrics, GET /healthz (outside /api for health) | owner counts, public readiness |

For response rates count each application once in its applied-date cohort.
Screening, Interview, Offer or Rejected count as a reply. Ghosted does not.
This proxy depends on manual updates. No email is read.

## Trust boundaries

Derive workspace from session, filter every lookup, scope settings and guard
the 50-record Demo cap. Reset only synthetic data. Use HTTP-only same-site
cookies, secure in production, reject cross-origin writes, compare secrets
in constant time and throttle login and public AI use. Never log bodies,
tokens or database URLs. Limit external data to the JD and skill names.
Untrusted output is plain text. No provider calls in automated tests.

## Screen sketches

- Entry → owner password / enter shared Demo.
- Today → due count → overdue, today, next seven days → draft, copy,
  done, snooze or skip → stale records.
- Board → seven columns → role card → status selector. Stack on narrow screens.
- Detail → JD panel → editable application fields → stage timeline.
- Stats → weekly totals → response by source with readable counts.
- Settings → skills → rule offsets → save. Show inline errors and focus rings.

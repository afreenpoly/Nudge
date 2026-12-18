# Operational checks

GET /healthz checks database connectivity and returns 503 on storage errors.
Join X-Request-ID to the structured request log. Keep method, endpoint name,
status and elapsed milliseconds only. No application text, credentials or
query string in that log. Keep optional external telemetry off by default.

After owner login open /api/metrics. Inspect the 20 newest service runs,
last successful daily-digest and demo-reset by name, application count and
private analysis path totals. A null fallback rate means no attempts.
A missing finish time can indicate an interrupted job. If a scheduled run
is more than a day late check Actions, service sleep and database usage.
Database outages can prevent even a failure row. Inspect Actions as well.

## Deployment baseline · 18 December 2026

Both manually dispatched jobs appeared in owner metrics with successful
status. The digest recorded no email delivery, as intended. A Demo session
received 403 from the metrics endpoint. This baseline proves connectivity
and separation, not a week of use. Keep actual scheduled runs distinct
from manual dispatches in the evidence.

## Seven-day observation record

Pending actual owner use. Record local date, cold or warm start, elapsed time
until the next action is clear, due items correctly flagged, errors and job
results each day. Record only anonymous totals. Include days with no due
work. Compare to [the original targets](UNDERSTAND.md). No uptime or
improvement inferred from automated checks.

Use the owner workspace for the trial. Demo is shared and resets every night.
For each day, note a single anonymous line privately. Share only aggregate
observations for the public evidence. If the trial starts later, move the
dates. Do not count missing days as successful checks.

| Local day | Cold / warm / unknown | Seconds from visible list to decision | Correctly flagged / due | Done on time / eligible | Issue or useful change |
| --- | --- | --- | --- | --- | --- |
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |
| 4 | | | | | |
| 5 | | | | | |
| 6 | | | | | |
| 7 | | | | | |

Record startup time separately. Use 0/0 for zero eligible tasks and leave
the corresponding percentage undefined. Do not include names, links, text
from messages, job descriptions or credentials.

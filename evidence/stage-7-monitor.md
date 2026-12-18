# Stage 7 evidence

Owner confirmed Astra 6.3 with High effort for this session. Recommendations below describe task fit.

Prompt excerpt from the brief — “build in small verified steps”.

## M12 · record request IDs, cron history and owner metrics

Medium recommended for private operational data.

[Runbook](../docs/MONITORING.md) and [tests](../backend/tests/test_metrics.py) check a synthetic digest, owner-only metrics and log redaction. Database errors can prevent a heartbeat. Cross-check Actions independently. Seven days of observations outstanding.

Commits in order · [3e96c49](https://github.com/afreenpoly/Nudge/commit/3e96c49)

## Production baseline · 18 December 2026

Cross-checked the owner metrics view with the [manual digest](https://github.com/afreenpoly/Nudge/actions/runs/50236447040)
and [manual reset](https://github.com/afreenpoly/Nudge/actions/runs/50236544643).
Both recent rows reported success. The digest reported sent=false. Signed
out of the owner workspace and verified Demo received 403 from /api/metrics.
The [private observation template](../docs/MONITORING.md) separates startup
time from the actual daily decision. No owner observations have been supplied.

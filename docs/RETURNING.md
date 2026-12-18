# First 30 minutes back

- **0–5 min.** Read AGENTS.md and PROGRESS.md. In PowerShell check
  `git status`, `git log --oneline -10`, `git rev-parse --show-toplevel`
  and `git remote -v`. Confirm the Nudge origin. Run
  `git config core.hooksPath .githooks` then `git hook run pre-commit`.
  Check the latest successful main run and release in GitHub.
- **5–10 min.** Look for the verified origin in README or Render. Request
  /healthz and wait through a cold start. A database query wakes idle Neon.
  For a persistent 503 check project suspension, transfer and compute limits,
  DATABASE_URL and migration logs. [Production health](https://nudge-swtl.onrender.com/healthz).
- **10–15 min.** Try Demo in a private browser. After owner sign-in inspect
  /api/metrics. In Actions select each disabled schedule and Enable workflow.
  Check APP_URL and SCHEDULES_ENABLED, then dispatch daily-digest manually.
  Demo reset replaces all shared records. Never run it as a harmless probe.
- **15–20 min.** Run [the local quickstart](../README.md) on a separate
  database. State lives in instance/nudge.db, the Compose data volume or
  hosted Neon. Avoid deleting volumes. Confirm backup availability before
  touching a production schema.
- **20–25 min.** Rotate APP_PASSWORD and SECRET_KEY in Render to invalidate
  sessions. Rotate CRON_TOKEN in Render and Actions together. Replace a
  compromised deploy hook at its source and update RENDER_DEPLOY_HOOK.
  Rotate database and model credentials at the provider first. Never paste
  secrets in commits, tickets or logs.
- **25–30 min.** Review Dependabot changes one at a time. Recreate the
  environment from manifests and run [checks](TESTING.md). Confirm the next
  scheduled run later. See PROGRESS.md for unfinished deployment, real usage
  evidence and final release checks.

These time boxes are targets. Recovery has not been timed.
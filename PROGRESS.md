# Nudge progress

Workshop 17 December 2026 · Confirmed deadline 15 January 2027

- [x] M0 Repository safeguards, documentation and provider checks
- [x] M1 Owner interview and problem evidence
- [x] M2 Four-week milestones and risks
- [x] M3 Contracts, diagrams, decisions and wireframes
- [x] M4 Backend, schema, migrations and CRUD
- [x] M4b Minimal hosted application
- [x] M5 Follow-up logic and Today
- [x] M6 Authentication and workspace isolation
- [x] M7 Job description analysis
- [x] M8 Today and Board UI
- [x] M9 Details, Settings, Stats and accessibility
- [x] M10 Coverage, failures and end-to-end flow
- [x] M11 Production hardening and rollback
- [ ] M12 Operational evidence including a real week of usage
- [ ] M13 Workflows, release packaging and hook review
- [ ] M14 Submission review, screenshots and v1.0.0

## Last session

18 December 2026 · [Live Nudge](https://nudge-swtl.onrender.com/) deployed from 2814f0e. Verified /healthz and synthetic Demo on Render Free with Neon Free in Singapore. GitHub repository secrets configured.
CI passed on f725641 including Compose startup. The local app, 35 backend tests, 3 UI tests and one Playwright flow passed.
Two manual job runs recorded in production. Stage 4 and M11 complete. Render confirmed f725641 via the deploy hook. Owner access and Demo separation verified. Stages 7 and 8 and the version tag remain open.
Use the confirmed Astra 6.3 High session only for work already logged.

### Run this checkout in PowerShell

```powershell
.\.venv\app\Scripts\python.exe -m flask --app backend.app db upgrade
.\.venv\app\Scripts\python.exe -m flask --app backend.app seed
.\.venv\app\Scripts\python.exe -m flask --app backend.app run
```

These commands assume the local SQLite default. For a new clone see README.md.

## Next up

M13: verify GitHub Actions runs with event schedule for demo-reset and
daily-digest. Earliest expected slots are 19 December 2026 at 00:15 and
09:00 IST respectively. Check owner metrics against actual completion times.
Record links in evidence/stage-8-automate.md and docs/AUTOMATION.md.

M12: ask the owner for seven real days of anonymous observations using
docs/MONITORING.md and update evidence/stage-7-monitor.md. Do not infer
usage from cron runs. Complete outstanding stage tags only after their checks.
M14: refresh the scorecard, verify release readiness and test the downloaded
v1.0.0 bundle after the release job runs.

```powershell
Get-Content -Encoding UTF8 AGENTS.md, PROGRESS.md
git status
git log --oneline -10
git rev-parse --show-toplevel
git remote -v
Get-Content -Encoding UTF8 evidence/STAGES.md, evidence/MODEL_LOG.md
Get-Content -Encoding UTF8 docs/UNDERSTAND.md, docs/DEPLOY.md
```
Follow AGENTS.md, confirm session settings and run available gates before commits.

## Known issues

- Seven-day usage observations outstanding. Cardless free plans only.
- Email deferred. Job fetching remains outside scope.
- Enable the repository hook on each clone.

## Decisions pending for me

Owner approved project-local dependencies and new cardless free services.
Confirm real usage observations before closing stage 7. Two one-time
device check-ins requested for 19 December (timer verification) and
25 December (ask for seven days of actual use).

# Nudge progress

Workshop 17 December 2026 · Confirmed deadline 15 January 2027

- [x] M0 Repository safeguards, documentation and provider checks
- [x] M1 Owner interview and problem evidence
- [x] M2 Four-week milestones and risks
- [x] M3 Contracts, diagrams, decisions and wireframes
- [x] M4 Backend, schema, migrations and CRUD
- [ ] M4b Minimal hosted application
- [x] M5 Follow-up logic and Today
- [x] M6 Authentication and workspace isolation
- [x] M7 Job description analysis
- [x] M8 Today and Board UI
- [x] M9 Details, Settings, Stats and accessibility
- [x] M10 Coverage, failures and end-to-end flow
- [ ] M11 Production hardening and rollback
- [ ] M12 Operational evidence including a real week of usage
- [ ] M13 Workflows, release packaging and hook review
- [ ] M14 Submission review, screenshots and v1.0.0

## Last session

18 December 2026 · Hosting preflight. Neon Free in Singapore showed an empty
public schema in Nudge. The Blueprint now matches its region and generates
owner, session and cron secrets. M14 documentation and capture prepared.
CI passed on 1237f4b including Compose startup. The local app, 35 backend tests, 3 UI tests and one Playwright flow passed.
Stage 4 still needs the M4b live result. M11–M14 are partially implemented.
Use the confirmed Astra 6.3 High session only for work already logged.

### Run this checkout in PowerShell

```powershell
.\.venv\app\Scripts\python.exe -m flask --app backend.app db upgrade
.\.venv\app\Scripts\python.exe -m flask --app backend.app seed
.\.venv\app\Scripts\python.exe -m flask --app backend.app run
```

These commands assume the local SQLite default. For a new clone see README.md.

## Next up

M4b and M11 first. Use the new Nudge Neon project and confirm Render access.
Follow docs/DEPLOY.md, verify the live origin, update README.md and this file,
check Actions and smoke-test a fresh Demo. Collect seven dated owner observations
in docs/MONITORING.md before closing M12. Verify schedules, tags and the release
bundle before publishing v1.0.0.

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

- No verified live URL or seven-day observations yet. Cardless free plans only.
- Email deferred. Job fetching remains outside scope.
- Enable the repository hook on each clone.

## Decisions pending for me

Owner approved project-local dependencies and new cardless free services.
Confirm real usage observations before closing stage 7.

# Nudge progress

Workshop 17 December 2026 · Confirmed deadline 15 January 2027

- [x] M0 Repository safeguards, documentation and provider checks
- [ ] M1 Owner interview and problem evidence
- [ ] M2 Four-week milestones and risks
- [ ] M3 Contracts, diagrams, decisions and wireframes
- [ ] M4 Backend, schema, migrations and CRUD
- [ ] M4b Minimal hosted application
- [ ] M5 Follow-up logic and Today
- [ ] M6 Authentication and workspace isolation
- [ ] M7 Job description analysis
- [ ] M8 Today and Board UI
- [ ] M9 Details, Settings, Stats and accessibility
- [ ] M10 Coverage, failures and end-to-end flow
- [ ] M11 Production hardening and rollback
- [ ] M12 Operational evidence including a real week of usage
- [ ] M13 Workflows, release packaging and hook review
- [ ] M14 Submission review, screenshots and v1.0.0

## Last session

17 December 2026 · M0 only. Verified empty origin and main. Added the working
agreement, MIT license, starter README, blank environment template, local
secret guard, [provider findings](docs/DEPLOY.md) and [evidence](evidence/README.md).
Synthetic rejection and clean-index checks passed. Application gates do not exist yet.

## Next up

Wait for explicit **go** before M1. Start in PowerShell at the project root.

```powershell
Get-Content AGENTS.md, PROGRESS.md
git status
git log --oneline -10
git rev-parse --show-toplevel
git remote -v
Get-Content evidence/STAGES.md, evidence/MODEL_LOG.md
```

Verify origin, ask the model and effort question and log the answer. Recommend
high effort for interview synthesis and competitor comparison. Ask at most five
questions before writing docs/UNDERSTAND.md and the entry named in register
row 1. Update the evidence index, scorecard and this file. Verify before tagging.

## Known issues

- Render Free blocks Gmail SMTP. Use Today. Recheck quotas before provisioning.
- No app or live URL yet. Keep private data off the public skeleton before M6.
- The secret guard uses patterns and needs activation on each new clone.

## Decisions pending for me

Authorize M1 with “go”. No hosting or dependency changes authorized yet.

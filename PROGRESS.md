# Nudge progress

Workshop 17 December 2026 · Confirmed deadline 15 January 2027

- [x] M0 Repository safeguards, documentation and provider checks
- [x] M1 Owner interview and problem evidence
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

18 December 2026 · Confirmed Nudge and the workshop labels. Verified hook
setup in Git Bash on Windows. Used the supplied interview to document
[the problem](docs/UNDERSTAND.md) and [stage 1 evidence](evidence/stage-1-understand.md).
No missed follow-ups reported. The question is whether a daily decision
takes less time than in the existing table. No app or measured baseline yet.

## Next up

Wait for explicit **go** before M2. Start in PowerShell at the project root.

```powershell
Get-Content -Encoding UTF8 AGENTS.md, PROGRESS.md
git status
git log --oneline -10
git rev-parse --show-toplevel
git remote -v
Get-Content -Encoding UTF8 evidence/STAGES.md, evidence/MODEL_LOG.md
Get-Content -Encoding UTF8 docs/UNDERSTAND.md, docs/DEPLOY.md
```

Verify origin, ask the model and effort question and log the answer. Recommend
High for the four-week schedule, dependencies and risk trade-offs. Write
docs/PLAN.md and evidence/stage-2-plan.md. Reserve time for a week of real
observations before submission. Update the register, index, scorecard and
this file. Run the available gates, commit and verify before tagging and pushing.

## Known issues

- Email postponed. Revisit ADR 0001 in M3 with runner-based email and an
  HTTPS email API as options. No email work in M1 or M2.
- The most time-consuming pain is search filtering. Job fetching remains out
  of scope. All proposed success targets still need validation.
- No app or live URL yet. Keep private data off the public skeleton before M6.
- The secret guard uses patterns and needs activation on each new clone.

## Decisions pending for me

Authorize M2 with “go” and share available hours and blocked dates for the
schedule. No hosting or dependency changes authorized yet.

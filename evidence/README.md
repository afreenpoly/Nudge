# Codex Evidence Pack

[Stage register](STAGES.md) · [Model log](MODEL_LOG.md) · [Scorecard](SCORECARD.md)

## M0 · 17 December 2026

Goal was to establish a safe public repository and check feasibility before
implementation. The request was “Do Module 0 only.” Repository inspection
showed an unborn main and matching origin. The sandbox blocked DNS and Git
metadata writes. Retried with scoped permissions. Remote HEAD and main were empty.

- [Agent instructions](../AGENTS.md) make the session and commit procedure repeatable.
- [Provider review](../docs/DEPLOY.md) compared Render's blocked ports with
  Gmail's required ports. The hosted reminder stays in Today.
- [Staged guard](../.githooks/pre-commit) rejected a synthetic password via
  `git hook run pre-commit` without printing it. Removed the probe from the
  index and reran successfully. `git check-ignore .env .env.local` matched both.
  No app manifests, tests, lint or build yet.
- Locate the bootstrap commit with `git log --diff-filter=A -- AGENTS.md`.
  No stage tag applies. See the model log for confirmed settings.

Next time, check outbound network restrictions before selecting optional
integrations. Review provider quotas again before provisioning.

## Stage 1 · 18 December 2026

[Interview findings and comparison](../docs/UNDERSTAND.md) ·
[Stage evidence and Git references](stage-1-understand.md)

## Reading the evidence

Use the register to distinguish published tags from partial entries.
M2 onward used the owner-confirmed Astra 6.3 High session. The instruction
“Go ahead and complete all the module” authorized continuing across modules.
We retained local checks and documented missing cloud proof rather than
estimating operational results. [Progress](../PROGRESS.md) tracks remaining work.

[Stage 2 evidence](stage-2-plan.md)

[Stage 3 evidence](stage-3-design.md)

[Stage 4 evidence](stage-4-build.md)

[Stage 5 evidence](stage-5-test.md)

[Stage 6 evidence](stage-6-deploy.md)

[Stage 7 evidence](stage-7-monitor.md)

[Stage 8 evidence](stage-8-automate.md)

## Submission preparation

Reviewed the [synthetic capture](screenshots/today.png) against the
[judge route](../docs/DEMO.md). The [recovery checklist](../docs/RETURNING.md)
separates local state from the hosted database. [Live Demo](https://nudge-swtl.onrender.com/)
and [rollout proof](stage-6-deploy.md) are available. The observation week,
first automatic runs and final downloadable release are outstanding.
Next time start the account checks before local development.

The staged guard passed the synthetic rejection test in M0. A scan using
the same credential patterns found no matches across the 17 commits through
1237f4b. Pattern matching cannot establish the absence of all private data.

## Readiness review · 18 December 2026

- Public repository with commit history, root instructions and tags for stages 1–6.
- Eight entries available, with real-use results and timer evidence still pending.
  The unconfirmed M1 effort remains unknown, user to fill.
- Verified [public Demo](https://nudge-swtl.onrender.com/), private access,
  signed-out denial, JD fallback, [CI](https://github.com/afreenpoly/Nudge/actions/runs/50236257037)
  and both [manual jobs](../docs/AUTOMATION.md). Cold-start delay is a documented
  provider estimate. No measured cold start or recovery time claimed.
- Release preparation uses a tracked-file archive. Test the published bundle
  in a fresh extraction after the v1.0.0 workflow. A preview ZIP is not
  the final GitHub release.
- Privacy review covers staged credential patterns and synthetic fixtures.
  Review release contents and history again at sign-off. No scope additions.

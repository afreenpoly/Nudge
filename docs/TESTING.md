# Verification

From the repository root in PowerShell with the project environment active,
after installing the dependencies in the README:

```powershell
python -m ruff check backend
python -m pytest backend/tests -q --cov=backend.app --cov-report=term-missing --cov-fail-under=85
npm.cmd --prefix frontend run lint
npm.cmd --prefix frontend test -- --run
npm.cmd --prefix frontend run build
Push-Location frontend
npx.cmd playwright install chromium --only-shell
npm.cmd run e2e
Pop-Location
```

18 December 2026, M10 local Windows run on Python 3.12.16. 33 backend tests
passed, 447 of 471 statements covered (94.90%), including 29/29 in rules.
Three component tests and one Chromium smoke test passed. The smoke test
starts scripts/smoke.py with in-memory SQLite and no provider key. It opens
Demo, analyzes a fake JD, creates an application, checks a 390px Board,
completes a task, saves settings and checks stats. Set CAPTURE=1 in the
environment to regenerate the [Today capture](../evidence/screenshots/today.png).

Coverage includes mocked outages, duplicate moves, late tasks, local
midnight, cross-workspace access and invalid provider output. The browser uses
a built Vite bundle served by Flask. This run does not verify Postgres,
Docker, real providers, hosting or assistive technology. Repeat after changes.

## After instrumentation

On 18 December the Windows rerun passed 35 backend tests with 518/546
statements covered (94.87%). The rules module retained full statement
coverage. Three Vitest tests and one Chromium flow also passed.

[GitHub CI for 1237f4b](https://github.com/afreenpoly/Nudge/actions/runs/50149083960)
passed on Linux, including the Docker Compose build, service startup,
readiness request and SPA root check. This was a disposable CI environment.

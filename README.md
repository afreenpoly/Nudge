# Nudge

**Never let a job application go quiet without you knowing.**

[Open Nudge](https://nudge-swtl.onrender.com/) · [Demo walkthrough](docs/DEMO.md)
· [Health](https://nudge-swtl.onrender.com/healthz)

Select **Explore Demo** on the live page. No account required. Allow about
a minute for the free service to wake.

I already check my applications daily. When a reply takes weeks, I want to
know which roles deserve attention and which can wait. Nudge turns
status changes into dated tasks and explains how a job fits my skills.

[Read the interview findings, alternatives and proposed measures](docs/UNDERSTAND.md).

## Try the Demo in 60 seconds

On the live page or after starting locally, choose **Explore Demo**. Open the first overdue
reminder, expand its draft, copy the message and click Done. Visit Board,
choose Interview for an Applied role and click Move. Return to Today to
see the new tasks. Use synthetic data only. Demo changes are shared.

Paste a job description to extract role details, compare skills and draft a
message. Keyword rules work without a model key. No automatic outreach.

## Project status

Demo verified locally and on Render. [Both scheduled jobs passed manual checks](docs/AUTOMATION.md).
Automatic trigger evidence, a real observation week and v1.0.0 are pending. [Current checklist](PROGRESS.md).

![Today with synthetic Demo tasks](evidence/screenshots/today.png)

```mermaid
flowchart LR
  Browser -->|React assets and JSON| Flask
  Flask -->|production| Neon[(Postgres)]
  Flask -->|local| SQLite
  Flask -->|optional| Groq
  Actions -->|scheduled POST| Flask
```

Flask serves the Vite build in one container to keep hosting simple.
SQLAlchemy supports local SQLite and hosted Postgres. See the
[provider checks](docs/DEPLOY.md) for limits and the SMTP restriction.

## Working on the repository

After each new clone, run these commands from the repository root in
PowerShell or Git Bash. The setting applies only to this clone.

```sh
git config core.hooksPath .githooks
git hook run pre-commit
```

The second command should exit successfully on a clean checkout.
The hook checks common credential patterns and private filenames. Review
changes manually too. Keep [.env.example](.env.example) free of secrets.

## Run locally

Start in the Nudge root. Use current Docker Compose v2 with optional env file
support or Python 3.12 and Node 24. The shared Demo works without credentials.
Never enter personal data there. No LLM account required.

### Docker

```powershell
docker compose up --build
```

Open http://127.0.0.1:8000 and choose **Explore Demo**. Stop with
`docker compose down`. The named volume persists SQLite. Omit a hosted
DATABASE_URL locally. Startup runs migrations against the configured database.

### Without Docker on Windows

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r backend/requirements.txt
npm.cmd --prefix frontend ci
npm.cmd --prefix frontend run build
python -m flask --app backend.app db upgrade
python -m flask --app backend.app seed
python -m flask --app backend.app run
```

Open http://127.0.0.1:5000. For frontend development, keep Flask running and
use `npm.cmd --prefix frontend run dev` in a second terminal. Rebuild after
editing before testing the Flask-served version.

### Checks

```powershell
python -m ruff check backend
python -m pytest backend/tests --cov=backend.app --cov-fail-under=85
npm.cmd --prefix frontend run lint
npm.cmd --prefix frontend test -- --run
npm.cmd --prefix frontend run build
Push-Location frontend
npx.cmd playwright install chromium --only-shell
npm.cmd run e2e
Pop-Location
```

[Strategy and measured results](docs/TESTING.md) · [CI](docs/AUTOMATION.md)

## Environment

Use process variables for direct Flask commands. Compose reads a local
ignored .env. Leave credentials blank in source control. Do not reuse secrets.

| Name | Purpose | Required | Example or default |
| --- | --- | --- | --- |
| DATABASE_URL | SQLAlchemy storage | Hosted | sqlite:///nudge.db locally, TLS Postgres URL hosted |
| SECRET_KEY | Sign login cookies | Hosted | Random per process locally |
| APP_PASSWORD | Enable private login | Owner | Set privately |
| CRON_TOKEN | Protect the two internal jobs | Hosted | Independent random value |
| COOKIE_SECURE | HTTPS-only cookies | Hosted | 1 on Render |
| APP_TIMEZONE | Calendar and display | No | Asia/Kolkata |
| LLM_PROVIDER | Model adapter | No | groq |
| LLM_API_KEY | Enable external analysis | No | Empty enables local rules |
| PORT | Container listen port | No | 8000 |

## How it works

- **Today** groups overdue, due and upcoming tasks. Applied sets days 7, 14
  and 21. Screening and Interview use the supplied interview date or move
  date plus one calendar day and five weekdays. Offer sets day two. Moving
  retires open tasks. Repeating a status has no effect. Snooze adds a day
  from the later of today and the due date. [Rule table](docs/DESIGN.md).
- **JD analysis** accepts up to 12,000 characters. Remove sensitive details.
  With a provider key the JD and skill names leave the app. Invalid responses,
  quota limits, timeouts and missing credentials fall back to local patterns.
  Score is the percentage of distinct extracted skills in Settings, rounded
  to an integer. Unknown skills can skew it. Review all suggestions and drafts.
- **Stats** shows seven local days of applications and first replies. The
  source chart tracks replies for roles applied to during that period.
  [Architecture](docs/ARCHITECTURE.md) explains storage and trust boundaries.

## Hosting and recovery

1. Create an empty Neon Free project and keep its TLS connection string private.
2. Connect this repo's main branch to Render via render.yaml. Select Free,
   set the required environment values above and verify /healthz and Demo.
3. Configure the GitHub Actions secrets RENDER_DEPLOY_HOOK and CRON_TOKEN,
   the APP_URL variable and finally SCHEDULES_ENABLED=true. Check successful
   CI, a manual digest and a separate scheduled run.
4. Expect Render to sleep after 15 idle minutes. Allow roughly a minute for
   a cold start. Keep hosted data off local disk. Neon also limits compute
   and transfer. Public schedules can stop after 60 inactive days.

See [provider limits and full rollout](docs/DEPLOY.md), [operational checks](docs/MONITORING.md)
and the [returning checklist](docs/RETURNING.md). If the page is missing,
rebuild Vite. If tables are missing, confirm the database target before
upgrading and seeding. A 401 means sign in again. A 429 means wait before
retrying. Use localhost over HTTP with secure cookies disabled only locally.

## Repository map

Backend logic lives in backend/app with migrations and tests beside it.
React and browser tests are under frontend. Scripts provide isolated smoke
data. See the [schedule](docs/PLAN.md), [judge guide](docs/DEMO.md) and
[evidence index](evidence/README.md).

[Working agreement](AGENTS.md) · [Progress](PROGRESS.md) ·
[Codex evidence](evidence/README.md) · [MIT license](LICENSE)

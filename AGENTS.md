# Nudge working agreement

Nudge is a solo job application tracker. The owner sees due follow-ups in Today.
Judges use an isolated, seeded Demo. The only smart feature analyzes pasted job
descriptions and drafts messages. Always support a local fallback. Never send
outreach. Target submission is 15 January 2027.

## Boundaries

- Work only in this project folder. Never read or modify another repository or
  folder or change global Git config. If unpaired, ask for the clone URL.
- Use main only. Before EVERY push run `git rev-parse --show-toplevel` and
  `git remote -v`. Confirm this root and both origin URLs match
  https://github.com/afreenpoly/Nudge (optional .git). Stop on mismatch.
  No force pushes, hard resets of published commits or history rewrites.
- Public history, logs, screenshots, fixtures and Demo must contain only synthetic
  data. Exclude employers, clients, real applications, contacts, addresses,
  phone numbers and credentials. Use a GitHub noreply commit identity.
  Secrets belong in environment variables. Ignore .env, maintain .env.example
  and run the staged secret guard. Review the diff manually too.
- Free plans only. Prefer no card. Avoid expiring storage. Verify current limits
  against providers and date links in docs/DEPLOY.md. Ask before dependencies,
  major restructuring, deployments, real migrations, external API calls or
  destructive operations. Never invent evidence. Write "unknown, user to fill".
- Scope freeze. Decline mailbox or LinkedIn integrations, signup, extensions,
  native mobile apps, payments, additional AI features and notifications beyond
  one optional daily owner email.

## Session protocol

1. Read AGENTS.md and PROGRESS.md. Run `git status`, `git log --oneline -10`
   and the root and remote checks above. Ask "Which model and reasoning effort are you running?"
   Log the answer in evidence/MODEL_LOG.md. Resume Next up only within authorization.
2. Before each module give two lines recommending effort and explaining why.
   Plan first. Use high for stages 1–3, provider research, rule logic, architecture
   and security review. Use medium for features, APIs, UI and tests. Use low
   for scaffolding, simple config, renames and formatting. Raise failed debugging
   one level from low or medium and record why. Log actual confirmed settings
   separately from recommendations. Never infer a model switch.
3. Commit coherent changes every 30–45 minutes or sooner. Before every commit
   run all available lint, backend tests, frontend tests and build. Record commands,
   failures and missing gates. Use `type(scope): summary` with feat, fix, docs,
   test, ci, chore or refactor. Body covers changes, rationale, tests and next step.
   Optional Stage and Module trailers. Model and Effort only when confirmed.
   Failing checks or unfinished handoff require `wip(scope): summary`.
4. After each module or large chunk verify root and remotes then run
   `git push origin main`. At session end, "low on tokens" or "stop", immediately
   update PROGRESS.md (checklist, last session, exact next commands/files, known
   issues and owner decisions), evidence and model log. Commit outstanding work,
   verify and push. Report stopping point and next start in three lines.

## Architecture and conventions

- backend/app hosts Flask JSON routes under /api, Pydantic inputs, SQLAlchemy
  models and a single pure follow-up module with an injectable clock. Use
  backend/migrations for schema changes. SQLite locally, Neon via DATABASE_URL
  in production. Store UTC and display Asia/Kolkata by default.
- Scope all queries and settings to the active workspace. Cap Demo at 50 applications.
  Rate limit login and Demo AI. Treat JD text as untrusted, limit to 12,000
  characters, send only JD and skill names, validate responses and fall back
  on errors. Use mocked providers in tests. Errors use {error:{code,message}}.
- frontend/src holds React, Router, Tailwind and Recharts. Provide keyboard
  and mobile actions plus empty, loading and error states. Flask serves Vite
  output from one Docker service. Actions handles CI and scheduled jobs.
- Keep changes targeted. Test behavior in backend/tests and frontend/tests.
  Review isolation, secrets and idempotency before marking work complete.

## PowerShell commands from root

Activate the guard with `git config --local core.hooksPath .githooks`.
The following are planned command contracts. Verify them as manifests land.

| Purpose | Command |
| --- | --- |
| Backend setup | `py -3.12 -m venv .venv` then `.\.venv\Scripts\Activate.ps1` then `python -m pip install -r backend/requirements.txt` |
| Backend run | `python -m flask --app backend.app run` |
| Backend checks | `python -m ruff check backend` and `python -m pytest backend/tests` |
| Frontend setup and run | `npm --prefix frontend ci` then `npm --prefix frontend run dev` |
| Frontend checks | `npm --prefix frontend run lint`, `npm --prefix frontend test -- --run`, `npm --prefix frontend run build` |
| Docker | `docker compose up --build` then `docker compose down` |

## Done

A module needs working scoped artifacts, review, passing applicable gates,
docs, progress, evidence with actual outcomes and a verified push. Link each
finished stage to its proof and publish its tag per evidence/STAGES.md.
For submission verify all eight entries, public history, green CI, a real
scheduled run, fresh-browser Demo and cold start, recovery instructions,
privacy, scope, live URL and runnable v1.0.0 GitHub release.

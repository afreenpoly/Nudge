# Nudge

**Never let a job application go quiet without you knowing.**

When applications pile up, a list of companies doesn't tell you who needs a
follow-up today. Nudge will turn application status changes into dated tasks.

## Planned experience

Save a role, mark it Applied and open Today to see the next action. After
seven days, copy a draft, follow up yourself and mark the task done or snooze
it. A board will track progress and weekly stats will show replies by source.

Paste a job description to extract role details, compare skills and draft a
message. Keyword rules will work without a model key. No automatic outreach.

## Project status

Module 0 contains documentation and repository safeguards. There is no runnable
app, live URL, Demo, screenshot or release yet. The planned judge path uses
synthetic applications in an isolated workspace.

```mermaid
flowchart LR
  Browser -->|React assets and JSON| Flask
  Flask -->|production| Neon[(Postgres)]
  Flask -->|local| SQLite
  Flask -->|optional| Groq
  Actions -->|scheduled POST| Flask
```

Flask will serve the Vite build in one container to keep hosting simple.
SQLAlchemy will support local SQLite and hosted Postgres. See the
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
Setup, test and deployment instructions will follow verified implementations.

[Working agreement](AGENTS.md) · [Progress](PROGRESS.md) ·
[Codex evidence](evidence/README.md) · [MIT license](LICENSE)

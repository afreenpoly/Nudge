# Stage 4 evidence

Owner confirmed Astra 6.3 with High effort for this session. Recommendations below describe task fit.

Prompt excerpt from the brief — “build in small verified steps”.

## M4 · add scoped application API, schema and event history

Medium recommended for CRUD and validation.

[API](../backend/app/api.py) and [tests](../backend/tests/test_api.py). Ran db init, migrate, upgrade and seed on disposable SQLite. Ruff flagged import order and UTC syntax, corrected with --fix. Repeated moves exercise idempotency. Next time add the lint config up front.

## M4b · serve React and database readiness from Flask

Medium recommended to integrate the build.

[Container](../Dockerfile) and [Blueprint](../render.yaml) package one service. Render requested sign-in and Docker was unavailable locally. Keep the deployment milestone open. Next time check account access before the build.

## M5 · schedule follow-ups and group due dates

High recommended for local dates and idempotency.

[Rules](../backend/app/rules.py) receive dates explicitly. [Tests](../backend/tests/test_rules.py) freeze a Friday, verify weekend handling and prove rejection retires snoozed work. Next time specify snooze behavior for overdue tasks earlier.

The first clock patch resolved to the Flask blueprint. Explicit module lookup fixed the target.

## M6 · isolate owner sessions and resettable Demo

Medium recommended for routes and High for security review.

[Auth](../backend/app/auth.py) uses scoped sessions. [Denial tests](../backend/tests/test_auth.py) target guessed IDs, the Demo cap, login bursts and resets. Server-local throttling resets on restart. Revisit if scaling past one worker.

## M7 · validate JD analysis and compute skill overlap locally

High recommended for untrusted input and Medium for adapter code.

[Adapter](../backend/app/jd.py) and [fake provider](../backend/tests/test_jd.py) exercise malformed output, timeouts and recalculated scores without network. Keyword rules miss unfamiliar skills. Expand only with reported examples.

## M8 · connect Today and Board to scoped sessions

Medium recommended for responsive UI and component checks.

[React client](../frontend/src/App.jsx) and [component tests](../frontend/tests/app.test.jsx) exercise entry, quiet-day feedback and status changes. Used buttons for touch and keyboard. Detail and statistics follow in M9.

## M9 · add JD form, settings and weekly response breakdown

Medium recommended for React forms and cohort queries.

[Screens](../frontend/src/Pages.jsx) and [API tests](../backend/tests/test_api.py) keep first replies distinct from application cohorts. A move through two response stages counts once. Revisit richer history only after observing actual use.

Commits in order · [0ccd8b4](https://github.com/afreenpoly/Nudge/commit/0ccd8b4) · [c124cb4](https://github.com/afreenpoly/Nudge/commit/c124cb4) · [391dbee](https://github.com/afreenpoly/Nudge/commit/391dbee) · [11c5335](https://github.com/afreenpoly/Nudge/commit/11c5335) · [6f114d6](https://github.com/afreenpoly/Nudge/commit/6f114d6) · [8919485](https://github.com/afreenpoly/Nudge/commit/8919485) · [6e733a5](https://github.com/afreenpoly/Nudge/commit/6e733a5)

## M4b completion · 18 December 2026

The owner requested deployment after sign-in. Checked the empty Neon public
schema, transferred the direct TLS URL through the Blueprint form and
verified the Render Free service in Singapore. The generated credentials
stay out of version control. [Service](https://nudge-swtl.onrender.com/)
returned an operational [health check](https://nudge-swtl.onrender.com/healthz).
Demo opened without login and displayed the seeded Board and a draft.
[First hosted revision](https://github.com/afreenpoly/Nudge/commit/2814f0e)
· [Stage snapshot](https://github.com/afreenpoly/Nudge/tree/stage/4-build).

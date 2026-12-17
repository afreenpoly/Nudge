# Stage 6 evidence

Owner confirmed Astra 6.3 with High effort for this session. Recommendations below describe task fit.

Prompt excerpt from the brief — “build in small verified steps”.

## M11 · require production credentials and gate rollout on CI

Medium recommended for startup and deployment configuration.

[Rollout](../docs/DEPLOY.md) and [hook](../.github/workflows/deploy.yml) separate an initial provision from later releases. Added a failure test for hosted SQLite. Dashboard required authentication. Live URL and rollback trial remain pending. Next time check sign-in during setup.

Commits in order · [65dc7b8](https://github.com/afreenpoly/Nudge/commit/65dc7b8)

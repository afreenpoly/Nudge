# Stage 6 evidence

## Hosting preflight · 18 December 2026

The Nudge Neon Free project is in Singapore. The production branch showed
an empty public schema. The [Blueprint](../render.yaml) specifies Singapore
because [Render defaults to Oregon](https://render.com/docs/blueprint-spec)
and fixes the region at creation. Three generated values keep credentials
out of the repository. The direct database URL still needs secure entry.

Owner confirmed Astra 6.3 with High effort for this session. Recommendations below describe task fit.

Prompt excerpt from the brief — “build in small verified steps”.

## M11 · require production credentials and gate rollout on CI

Medium recommended for startup and deployment configuration.

[Rollout](../docs/DEPLOY.md) and [hook](../.github/workflows/deploy.yml) separate an initial provision from later releases. Added a failure test for hosted SQLite. Dashboard required authentication. Live URL and rollback trial remain pending. Next time check sign-in during setup.

Commits in order · [65dc7b8](https://github.com/afreenpoly/Nudge/commit/65dc7b8)

# Stage 6 evidence

## Hosting preflight · 18 December 2026

The Nudge Neon Free project is in Singapore. The production branch showed
an empty public schema. The [Blueprint](../render.yaml) specifies Singapore
because [Render defaults to Oregon](https://render.com/docs/blueprint-spec)
and fixes the region at creation. Three generated values keep credentials
out of the repository. The direct TLS database URL was supplied in the Render environment form.

Owner confirmed Astra 6.3 with High effort for this session. Recommendations below describe task fit.

Prompt excerpt from the brief — “build in small verified steps”.

## M11 · require production credentials and gate rollout on CI

Medium recommended for startup and deployment configuration.

[Rollout](../docs/DEPLOY.md) and [hook](../.github/workflows/deploy.yml) separate an initial provision from later releases. Added a failure test for hosted SQLite. Dashboard required authentication. The initial attempt stopped at sign-in. Next time check sign-in during setup.

Commits in order · [65dc7b8](https://github.com/afreenpoly/Nudge/commit/65dc7b8)

## Verified rollout · 18 December 2026

After the owner signed in, browser controls and GitHub run inspection
confirmed the release path end to end. [CI](https://github.com/afreenpoly/Nudge/actions/runs/50236257037)
passed on [f725641](https://github.com/afreenpoly/Nudge/commit/f725641).
The [hook job](https://github.com/afreenpoly/Nudge/actions/runs/50236431021)
succeeded and Render identified that revision as live. This second check
matters because an accepted hook alone cannot prove a successful deployment.

[Live site](https://nudge-swtl.onrender.com/) · [Acceptance checks and rollback procedure](../docs/DEPLOY.md)
· [Stage snapshot](https://github.com/afreenpoly/Nudge/tree/stage/6-deploy).
No rollback or cold-start timing claimed.

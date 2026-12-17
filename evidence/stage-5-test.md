# Stage 5 evidence

Owner confirmed Astra 6.3 with High effort for this session. Recommendations below describe task fit.

Prompt excerpt from the brief — “build in small verified steps”.

## M10 · verify calendar boundaries and full Demo flow

Medium recommended for fixtures and browser checks.

[Results](../docs/TESTING.md) and [browser flow](../frontend/e2e/smoke.spec.js). Injected a database failure and local midnight. M10 measured 94.90% coverage, 33 backend and 3 component tests plus one Chromium pass. Vite warned about size, so split Stats out of initial load. Next time set a bundle budget earlier.

[Tagged snapshot](https://github.com/afreenpoly/Nudge/tree/stage/5-test) · [Commits](https://github.com/afreenpoly/Nudge/commits/stage/5-test)

A Windows default-encoding error interrupted the chart split. Vitest caught the missing import. Retried using explicit UTF-8 before rerunning the browser flow.

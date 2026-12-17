# Stage 8 evidence

Owner confirmed Astra 6.3 with High effort for this session. Recommendations below describe task fit.

Prompt excerpt from the brief — “build in small verified steps”.

## M13 · verify the image and schedule authenticated jobs

Low recommended for boilerplate, Medium for workflow validation.

[Workflows](../docs/AUTOMATION.md) and [Make targets](../Makefile) cover verification and conditional rollout. Cron uses a separate wake request to avoid replaying a destructive reset. First scheduled call requires hosted secrets. Confirm Actions runs before closing.

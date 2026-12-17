# Stage 8 evidence

Owner confirmed Astra 6.3 with High effort for this session. Recommendations below describe task fit.

Prompt excerpt from the brief — “build in small verified steps”.

## M13 · verify the image and schedule authenticated jobs

Low recommended for boilerplate, Medium for workflow validation.

[Workflows](../docs/AUTOMATION.md) and [Make targets](../Makefile) cover verification and conditional rollout. Cron uses a separate wake request to avoid replaying a destructive reset. First scheduled call requires hosted secrets. Confirm Actions runs before closing.

[Workflow commit](https://github.com/afreenpoly/Nudge/commit/1237f4b8fcb78dc95c3f0b4d78f5040e1ee51ca1). Local YAML parsing passed. A parser check alone does not validate GitHub execution.

[First green CI](https://github.com/afreenpoly/Nudge/actions/runs/50149083960)
verified installation, checks, migrations, Chromium and Docker startup on
Linux. Locally Docker was unavailable. Next time run this workflow at M4b.
Scheduling and CD remain unverified until hosting is configured.

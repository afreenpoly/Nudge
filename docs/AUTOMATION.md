# Repository automation

- Pull requests and main pushes run [CI](../.github/workflows/ci.yml).
  Inspect the first failing step before retrying. Coverage below 85% blocks
  the job. Chromium uses synthetic in-memory data. Compose tests the real image.
- A successful main push can trigger [deployment](../.github/workflows/deploy.yml).
  An absent hook skips deployment. Configure [service secrets](DEPLOY.md) first.
- [Daily digest](../.github/workflows/daily-digest.yml) at 09:00 IST and
  [Demo reset](../.github/workflows/demo-reset.yml) at 00:15 IST also support
  manual dispatch. Enable the SCHEDULES_ENABLED variable only after configuring
  the public Render origin and token. Use GitHub Actions failure notifications
  for the workflow owner. The failure step writes a visible annotation. No
  third-party notification destination or automatic email is configured.
  Check both Actions history and the owner metrics before calling a job proven.
  After 60 days without activity enable each disabled workflow again in Actions.
- [Dependabot](../.github/dependabot.yml) proposes weekly updates for review.
  Run the gates before merging. Local hook setup is in the [README](../README.md).
- [Release](../.github/workflows/release.yml) runs for version tags. After
  sign-off and green CI, verify the root and remote, tag the tested commit
  v1.0.0 and push that tag without force. Download the attached ZIP and check
  Compose from a fresh extraction. Never include .env in a release.

## What ran in production

On 18 December 2026, configured both repository secrets and the public
origin, then enabled both schedules. The [digest](https://github.com/afreenpoly/Nudge/actions/runs/50236447040)
and [Demo reset](https://github.com/afreenpoly/Nudge/actions/runs/50236544643)
were manually dispatched on main. Both succeeded. The [hook](https://github.com/afreenpoly/Nudge/actions/runs/50236431021)
deployed the tested revision after CI.

For timer evidence open each workflow in GitHub Actions and filter Event
to schedule. Confirm that the post job executed successfully, not merely
that a workflow exists. Compare with the corresponding completed row in
owner metrics. Times are nominal and runs can be delayed. A skipped job,
manual dispatch or local call cannot prove a timer fired.

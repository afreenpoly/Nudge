# Hosting feasibility

Checked official documentation on 17 December 2026. These are published
allowances. The initial review used documentation only. The production
checks below were performed on 18 December. Except where specified, account eligibility, card checks
and account-specific quotas are **unknown, user to fill**. Avoid paid upgrades,
billing details and metered overages.

## One container and persistent data

- [Render Free](https://render.com/docs/free) shares 750 instance hours per
  workspace per calendar month. One always-on instance in a 31-day month
  would use 744. After 15 idle minutes it sleeps. Allow about a minute to
  wake. Local changes disappear on sleep, restart or redeploy. Free Postgres
  expires after 30 days. Never put production SQLite on that disk.
- Hobby includes [5 GB outbound per month](https://render.com/docs/outbound-bandwidth)
  and [500 monthly build minutes](https://render.com/docs/build-pipeline).
  Without payment details, exhausted bandwidth can suspend services and
  exhausted build minutes can halt builds. Check usage before judging.
- [Neon Free](https://neon.com/pricing) has no stated trial deadline or card
  requirement. [Per project](https://neon.com/docs/introduction/plans) budget
  100 CU-hours and 5 GB public transfer monthly, 1 GB Postgres storage
  (20 GB across the account). At 0.25 CU that buys 400 active hours. Let
  compute sleep. Exceeding transfer can suspend compute. The recovery window
  is at most six hours or 1 GB of changes. Plan separate backups.

## Scheduling and reminders

[GitHub Actions](https://docs.github.com/en/billing/concepts/product-billing/github-actions)
offers free standard hosted runners for public repositories. Avoid larger
runners. Use main and UTC cron `30 3 * * *` for 09:00 India time. Allow delays
and cold starts when posting to /api/internal/daily-digest with X-Cron-Token.
Use a separate nightly Demo reset. [Schedules](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)
can be disabled after 60 days without repository activity. For each disabled
job, open Actions, select the workflow and click
[Enable workflow](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/disable-and-enable-workflows).
Verify the next run and its cron_run record.

### ADR 0001 — Hosted reminders

[Render Free](https://render.com/docs/free) blocks outbound ports 25, 465 and
587. [Gmail SMTP](https://developers.google.com/workspace/gmail/imap/imap-smtp)
uses 465 or 587. Use Today on Render and record email as unconfigured.
Keep SMTP optional only where permitted. No extra email service. An eligible
[Gmail app password](https://support.google.com/accounts/answer/185833)
requires two-step verification. [Consumer Gmail](https://support.google.com/mail/answer/22839)
can limit sending above 500 emails per day. Nudge permits one owner digest
daily at most and never sends job outreach.

## Job descriptions

Proposed default with a key is [Groq Free](https://console.groq.com/docs/rate-limits)
with `openai/gpt-oss-20b`. Published organization limits are 10 requests/min,
100/day, 8,000 tokens/min and 200,000/day. Confirm in the account before M7.
A character cap does not guarantee token fit. Rate limit Demo by IP and use
local rules on missing credentials, quota, timeout or invalid output.
Only send JD text and skill names. Use synthetic examples.

[Gemini](https://ai.google.dev/gemini-api/docs/pricing) also lists free access
for selected models and product improvement use of free-tier content.
[Active limits](https://ai.google.dev/gemini-api/docs/rate-limits) depend on
the project. Exact quota is unknown, user to fill. No second integration planned.

## Optional monitoring

[UptimeRobot Free](https://uptimerobot.com/pricing/) lists 50 monitors and
five-minute checks. Leave off by default. Frequent probes can prevent sleep
and consume database compute if health checks query Postgres.
[Sentry Developer](https://sentry.io/pricing/) lists 5,000 errors and 5 GB
of logs. Keep disabled until sensitive fields are excluded. Prefer local
structured logs and cron history first.

## First rollout

18 December 2026 recheck of the linked pricing pages confirmed the Render
750-hour allowance and Neon's cardless Free offering. [Live Nudge](https://nudge-swtl.onrender.com/) was verified on 18 December 2026. Both resources are in Singapore.
Use a new database only. Stop at any card request or paid-plan prompt.

1. Create one Free Neon project for Nudge. Choose a region close to Render.
   Select the new database and direct connection with TLS. Keep the connection
   string in the service environment only. Never put it in Git or Actions logs.
2. In Render choose New → Blueprint, connect only afreenpoly/Nudge on main
   and review [render.yaml](../render.yaml). Confirm Free web service, Docker,
   /healthz and no paid resources. Auto-deploy is disabled to wait for CI.
3. Supply DATABASE_URL only in the Blueprint form. Render generates independent
   APP_PASSWORD, CRON_TOKEN and SECRET_KEY values on first creation. Retrieve
   the owner password privately in the service Environment panel and store
   it in a password manager. COOKIE_SECURE must be 1.
   Leave the model key unset for the first smoke test. Initial creation
   triggers an image build. Startup upgrades the schema before seeding missing
   workspaces. Existing Demo edits survive restarts until a reset.
4. Open /healthz and expect HTTP 200 and status ok. In a fresh browser, visit
   /, choose Explore Demo, check a draft and move a synthetic row. Sign out
   and confirm /api/applications returns 401. Verify private login separately.
   Record the public origin in README and PROGRESS after verification.
5. In repository Settings → Secrets and variables → Actions, create the
   secret RENDER_DEPLOY_HOOK from the service's deploy hook, the matching
   CRON_TOKEN secret, and the variable APP_URL (public HTTPS origin without
   a trailing slash). Never store the deploy hook in a variable or the repo.
   Successful main CI triggers the hook. Check the deployed commit in Render.
6. Set the Actions variable SCHEDULES_ENABLED to true. Manually dispatch the digest and check /api/metrics while signed in as
   owner. Test Demo reset only with disposable data. Confirm a scheduled run
   separately. Monitor usage before enabling optional services.

## Production acceptance · 18 December 2026

The first Blueprint deployment used 2814f0e on Docker Free in Singapore.
After [CI passed](https://github.com/afreenpoly/Nudge/actions/runs/50236257037),
the [deploy workflow](https://github.com/afreenpoly/Nudge/actions/runs/50236431021)
called the service hook. Render marked f725641 live with trigger Deploy Hook.
The observed build and rollout times were 70 s for initial provisioning
and 56.1 s for the second deployment. These are deployment durations.
A sleeping-service wake time has not been measured.

Checked /healthz, Demo sign-in, draft display, a Saved → Applied move and
the resulting task on Today. Signing out returned 401 at /api/applications.
Owner login opened /api/metrics and a Demo session received 403 there.
The hosted walkthrough JD returned 67% overlap via local fallback. No live
model provider or email was enabled. No destructive rollback drill was run.

## Failure and rollback

If deployment fails, inspect the build and migration step without sharing raw
logs. Pause the hook by removing its secret. Verify the last healthy Git SHA.
Use Render's previous successful deploy only if the current schema is backward
compatible. Otherwise prepare a forward fix and test on a disposable database.
Before any real migration, get approval and verify a restorable backup.
Never automatically downgrade a live database. Recheck health, sign-in,
workspace isolation and scheduled calls after recovery.

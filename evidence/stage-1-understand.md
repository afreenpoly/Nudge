# Stage 1 evidence · 18 December 2026

## Goal

Identify a daily decision worth improving for one job seeker. Check the
original problem against the owner's experience and existing tools before
committing a four-week schedule.

## Artifacts and provenance

- [Interview synthesis, comparison and proposed tests](../docs/UNDERSTAND.md)
  and [revised pitch](../README.md) in
  [2f2c73b](https://github.com/afreenpoly/Nudge/commit/2f2c73ba7a765f01cd2c67f269f3ce8167d58aee).
- Separate setup fix in
  [306a792](https://github.com/afreenpoly/Nudge/commit/306a792bfd61bf3ddbe259904b95f76e683b0dd6).
- [Register](STAGES.md), [scorecard](SCORECARD.md), [session log](MODEL_LOG.md)
  and [handoff](../PROGRESS.md). The [stage/1-understand tag](https://github.com/afreenpoly/Nudge/tree/stage/1-understand)
  identifies the commit containing this evidence.

## Model and reasoning effort

The owner confirmed Astra 6.3. Actual reasoning effort is unknown, user to fill.
Low was recommended for the mechanical setup check. High was recommended for
reconciling conflicting evidence and distinguishing documented capabilities
from untested assumptions. Recommendations do not establish actual settings.

## How Codex helped

**Prompt excerpt:** “Be honest wherever my interview answers contradict the
project's premise”.

1. **Interview synthesis and self-review.** Compared the original missed-task
   claim with all five supplied answers. The owner had missed no follow-up.
   Changed the README and problem statement to focus on repeated checking.
   Kept the larger search-filtering problem visible and outside scope.
2. **Web research.** Reviewed eight source pages for five alternatives.
   A spreadsheet already highlights seven-day follow-ups and a tracker
   combines reminders with scoring. Replaced the novelty claim with a timed
   comparison against the owner's current table. Sources sit beside the
   claims in the interview document.
3. **Local verification.** Checked the instructions from a Windows clone.
   Git Bash passed a clean index, blocked an index-only synthetic credential
   and passed after the probe was removed. No fixture entered the commit.

## Problems and limits

The default Bash command pointed outside Git for Windows, so the test selected
the Bash bundled with Git explicitly. `git ls-files --eol .githooks/pre-commit`
showed LF in the index and working tree. No line-ending change was needed.

Checked tracked Markdown file targets and HTTPS URL syntax, ran
`git hook run pre-commit` and `git diff --cached --check` before committing.
No application lint, tests or build exist yet. The comparison used public
documentation. No tool trial, timing result or improvement is claimed.

## What I would do differently

Ask what consumes the most time before suggesting a solution. Time an existing
table review with a configured reminder early, then use matched scenarios
for the same decision in Nudge. Include days when no action is due.

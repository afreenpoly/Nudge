# When can I stop checking an application?

Stage 1 · 18 December 2026 · [Evidence](../evidence/README.md)

## The problem

I already check my tracker and email every day. I haven't missed a follow-up.
What bothers me is checking an application again and again when nothing has
changed. I want to know when it's worth acting and when I can leave it alone.

In mid-November I applied to two large employers. About a month later, both
sent standard rejections. I'd rather hear no early. I didn't lose money or
miss an opportunity that I know of. I spent attention on two unanswered
questions for weeks.

**That changes the original premise.** A missed reminder was the starting
hypothesis. The interview supports uncertainty during silence. Nudge cannot
make an employer answer sooner or know whether a decision has been made.
It can give me a date to reconsider and a reason to stop checking until then.

## How I work today

First-person summary of five supplied answers translated from Malayalam.
The estimates are mine, based on experience. They aren't usage analytics.

1. **Find roles.** I have seven LinkedIn alerts, four daily and three weekly.
   The same role can trigger several. I'd put search usefulness at about
   60–70%. Even with Boolean terms I can't tell whether a match came from
   the title or body. I still see video editing and social media roles.
   I tried Indeed and Naukri too, but most results I saw weren't relevant.
2. **Filter.** After tightening the terms and choosing the past week and
   entry level, I see up to about 30 results where I used to see 199+.
   I dismiss about 20–25 and find roughly five real matches. Dismissing
   results takes most of my time. These counts describe a search, not a
   weekly application total.
3. **Decide.** I read the job description (JD). If I think I fit more than
   roughly half the role, I apply. I ask AI for a second opinion only when
   I'm unsure. I have no weekly target. Some weeks I apply to two roles,
   other weeks many more.
4. **Apply and record.** Sometimes the listing redirects me to a careers
   site or applicant portal where I create an account and fill out a form.
   I track applications in a Notion table and mark rejections when I read
   the email. I know Airtable from another project. A spreadsheet would
   cover roughly 90% of the same workflow for me.
5. **Look for a contact when useful.** I find access outside my close
   network limited and wouldn't pay for Premium. I search the public web by
   site and job title, often through results pages 2–10. I save profile
   links to notes, then remove irrelevant ones. It takes time.

## Pain points in order

This ranking is inferred from the reported time and frustration. Only the
first item was explicitly described as taking the most time.

| Rank | Friction | What Nudge can do |
| --- | --- | --- |
| 1 | Duplicate alerts and irrelevant results consume most search time. | Assess one pasted JD. It won't reduce the number of alerts or fetch listings. |
| 2 | Finding someone I can actually contact is slow. | Let me skip a task. A draft is useful only if I have a channel. |
| 3 | A silent application keeps drawing my attention until a late rejection. | Give me a review date and show when nothing needs action. This is the primary product bet. |
| 4 | Borderline roles sometimes need a second opinion. | Show the skills behind the suggested match so I can disagree. |

Automatic job fetching was a preference in the interview. It stays outside
scope. If search cleanup is the only improvement that would make me switch,
this project may work as designed and still fail to earn daily use.

## One user and three jobs

**User story.** As someone who already checks applications daily, I want to
open Today and see which roles deserve action and why, so I can finish my
review without rereading every quiet application.

- When a JD looks borderline, help me see the required skills I have and
  the gaps before I spend time creating a portal account.
- When I open my tracker, help me choose between following up, waiting and
  skipping. An empty due list should let me close it confidently.
- When silence continues, prompt me to review the application. I decide
  whether to mark it Ghosted. If a late rejection arrives, I record it
  and expect old reminders to stop.

## What already exists

Checked 18 December 2026 against public product documentation and template
descriptions. These were desk checks. I haven't reported trying the competing
trackers. Product names identify tools, never application targets.

| Alternative | What the source describes | Implication for Nudge |
| --- | --- | --- |
| Huntr | [Resume-to-job scoring](https://help.huntr.co/en/articles/12241684-job-match-score) and an [application packet](https://help.huntr.co/en/articles/14367332-application-hub-and-packets) with follow-up copy. | A score and draft already exist together. Test whether a short skills profile is enough for my decision. |
| Teal | [Tracker guide](https://help.tealhq.com/en/articles/14435727-how-to-track-your-job-applications) pairs match scores with reminders, suggests one and two weeks, and offers stage-specific templates. | Closest overlap. Test whether creating and retiring tasks as status changes saves setup time. |
| Notion templates | [Tracker templates](https://www.notion.com/templates/category/job-application-tracking) organize postings and dates. [Database reminders](https://www.notion.com/help/reminders) can be set on date fields. | My existing table is a serious alternative. Compare with a configured date reminder too. |
| Sheets template | [This spreadsheet](https://crossworth.io/job-application-tracker) calculates a seven-day follow-up date, highlights due rows and counts tasks due today. | A first reminder alone gives me little reason to switch. |
| Simplify | [Tracker](https://help.simplify.jobs/articles/2140179-use-the-job-tracker) stores applications and notes. [Simplify+](https://help.simplify.jobs/help/articles/8197013-the-complete-guide-to-simplify) drafts follow-ups and thank-you notes. | Drafting is familiar. Keep sending under my control. |

I couldn't verify the exact behavior of every tool when a status changes
mid-schedule, which features every free account gets, or the automation in
each individual template. Missing documentation doesn't establish absence.

## Why try Nudge?

The idea isn't unique. The value to test is **configurable follow-up rules
plus an explainable JD match** in the table-checking habit I already have.
I can paste a JD, see skill overlap and review a draft even without an API
key. My rough 50% judgment includes context. A keyword percentage must never
decide whether I apply.

For example, after I mark a role Applied, the proposed defaults prompt me
on days 7 and 14 and ask me to review continued silence on day 21. If I
record a rejection on day 10, the later tasks should disappear. If nothing
is due, I should see that without opening the board. No message goes out.

## How I will tell whether it helps

Proposed targets only. No baseline timings or results have been collected.
Use synthetic records for published examples. Report counts alongside rates,
and report an empty denominator as unavailable.

| Question | Measurement | Proposed target |
| --- | --- | --- |
| Does silence get flagged? | On the first local-day review at or after the configured first deadline (default 7 days), count unchanged Applied records with a due or overdue task divided by all such records awaiting first review. Check days 6, 7 and 8, including a missed visit. | 100% flagged once due, zero early flags or duplicates. |
| Can I finish the daily decision faster? | Alternate ten matched synthetic scenarios between my table and Nudge, including empty days. Time from visible list to correctly naming the first due action or saying none. Record wrong answers and cold starts separately. | Correct in under 10 seconds in at least 9 of 10 Nudge trials and faster median than my table. |
| Do I follow up when appropriate? | Over a week, divide eligible nudges manually marked done by the end of their original due day by all nudges due with a usable contact and no intervening reply. Count snoozes and skips separately. | Try 80% or better. Report raw counts and extend the trial if fewer than five qualify. A click alone cannot prove delivery. |
| Does the JD check help when I'm unsure? | On five synthetic borderline JDs, record my initial reasoning, then check each explanation against the text and skills profile, including a run without a key. | At least four explanations identify a verifiable match or gap useful to my decision. Record invented skills separately. |

The decision-time comparison is the main test. If my table is as fast and
clear, revisit the case for switching even if every scheduling test passes.
Employer reply speed and offers are outside my control.

## Assumptions, constraints and unresolved decisions

- **Data quality.** I must record changes myself. A missed update can create
  a misleading prompt. Confirm whether an edit, a completed nudge or only a
  status change should reset the stale-application clock.
- **Contact access.** Some portal applications have no reachable person.
  Should skipping the first nudge leave the second one scheduled?
- **Timing.** Are 7, 14 and 21 days useful in practice? What should happen
  when I enter an application several days after submitting it?
- **Scope and time.** One builder, one owner, a separate synthetic Demo,
  free services only and a 15 January 2027 deadline. Reserve a week for
  observations. [Hosting limits](DEPLOY.md) can delay first load. Email is
  postponed until the M3 review of ADR 0001. No imports, scraping or outreach.
- **Trust.** Treat pasted text as untrusted. Keep the optional provider
  limited to JD text and skill names. Test local extraction when unavailable.
  Keep personal records, contacts and raw correspondence out of public proof.

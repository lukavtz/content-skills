---
name: content-operator
description: >-
  Routes a content operation across the 14-skill pack and owns the weekly loop: which skill runs
  next, which artifact moves forward, and what the week's calendar is. Run when the operator does
  not know which skill to open, when a week is starting and nothing is scheduled, when a draft is
  stuck between two stages, or when one artifact has to become an input for the next stage. Holds
  the dispatch table every sibling's "not for X" line is checked against. Not for doing the stage
  work itself — opening the skill the table names does that.
license: MIT
metadata:
  version: 0.1.0
  platforms: [telegram, tiktok, youtube, threads]
  updated: 2026-12-07
---

# Content operator

One week is one chain: evidence becomes an angle, the angle becomes a hook and a script, the script
becomes native assets per platform, the assets pass checks, a human approves, the queue publishes,
the numbers come back and set up the next week. Every break in that chain has the same shape — a
stage handed the next stage nothing usable, or two stages ran at once and the operator could not say
which result came from which change. This skill holds the chain: the order, the artifact at each
seam, and the table that says which skill owns which stage. It does not write posts, scripts, or
diagnoses; it decides who does and what they must hand back.

The pack is 14 skills cut by the decision the operator must make, not by platform feature. A wrong
route costs more here than in a broad pack, because each skill is deeper — so dispatch lives in one
table, in this file, and every sibling's "not for X" line must agree with it.

## When this fires

- A week is opening and no asset, no angle and no queue exist yet.
- The operator has a result they want ("more saves", "the channel feels flat") and cannot name the
  skill that produces it.
- A draft reached the wrong reviewer: a script reviewed for caption length, a caption reviewed for
  retention.
- Two skills both look plausible for the same job, and running both would make the outcome
  unattributable.
- A stage output exists but the next stage cannot start from it — the seam, not the stage, is
  broken.

Not for the stage work: research, voice, hooks, scripts, platform assets, metrics, approval and
limit checks each belong to the skill the router table names. This skill runs the operator, not the
craft.

## The weekly loop

Seven stages in fixed order. A stage starts only when the previous stage's artifact exists in the
schema `references/weekly-loop.md` defines. Stages 1 and 7 are the only ones that read the outside
world; 2 through 6 work on material already in hand.

| # | Stage | Owning skill | Produces | Done when |
|---|---|---|---|---|
| 1 | Research | `audience-research`, `trend-radar` | audience brief + language bank; trend card with go/no-go | the week's candidate ideas cite a verbatim or a live trend, never both invented |
| 2 | Angle | `content-operator` decides, the operator picks | one chosen angle with its evidence line | exactly one angle is selected and its evidence is quotable |
| 3 | Hook and script | `hook-engine`, `retention-script` | hook block; beat sheet with retention targets | the hook is extracted from the chosen angle and the beat sheet names where each beat pays it off |
| 4 | Adapt | `repurpose-matrix`, then the platform skill | per-platform adaptation plan; one native asset per target platform | every target platform has an asset that is not a copy of another platform's asset |
| 5 | Check | `platform-specs`, `brand-voice` | pass/fail limit report; voice check report | both reports pass, or every failure is fixed and re-run |
| 6 | Approve | `publishing-ops` | approved queue entry with a named human approver | a human approved; nothing enters the queue on the pack's own authority |
| 7 | Measure | `content-analytics` | diagnosis + next experiment | the diagnosis names one variable and the next week's candidates carry that experiment |

Stage 2 has no skill of its own on purpose. Choosing between three researched angles is a judgement
the operator makes with the brief in front of them; a skill that scores angles would hide which
evidence was picked. Record the choice and its evidence line so stage 7 can attribute the result.

Stage order is not negotiable, but a stage can be re-entered. A failed check at stage 5 goes back to
stage 4 or 3 — never to stage 6 — and only the failed asset is re-run. When a check failure is
caused by the angle itself rather than by the execution, go back to stage 2 and say so.

### First run, when there is nothing to research

A channel with one post and no replies cannot pass stage 1: `audience-research` needs harvested
artifacts and a pain needs two distinct authors, and `trend-radar` refuses to invent a trend. Do not
fake a brief to unblock the loop. Run the bootstrap instead:

1. `brand-voice` on the posts that exist. One sample gives a `thin` profile — it is advisory until
   recalibration, not law (see `brand-voice`).
2. Publish 3–5 pieces in the operator's existing voice, one variable at a time, and record the
   platform's own numbers for each.
3. Re-enter stage 1 once there are artifacts to read: the first comments, the first replies, the
   first saves. That is the earliest honest brief.

Until then, stages 2–7 run with the brief marked `thin`, and stage 7's diagnosis is limited to
delivery questions (did it reach anyone at all) rather than audience questions.

## Router table

Single source of truth for dispatch in this pack. Each skill's own "Not for X" line must name the
same sibling this table names in its last column.

| # | Skill | Produces | Fire when | Wrong choice for |
|---|---|---|---|---|
| 1 | `content-operator` | decision: which skill, which asset, which day | the route is unclear, a week is empty, or a seam between stages is broken | producing any stage artifact |
| 2 | `brand-voice` | `voice.md` profile with measured rules and banned patterns | a draft "does not sound like us", a channel starts, a second writer joins | collecting the audience's words (`audience-research`) or opening the post (`hook-engine`) |
| 3 | `audience-research` | audience brief + verbatim language bank | the operator cannot say who watches or which pain repeats | writing in the channel's voice (`brand-voice`) |
| 4 | `hook-engine` | hook block: spoken, on-screen, opening visual | the opening must earn the next second or the tap | structuring the body (`retention-script`) |
| 5 | `retention-script` | beat sheet with retention targets | the body has to hold to the end or the mid-point | writing the opening line (`hook-engine`) |
| 6 | `trend-radar` | trend card + latency window + go/no-go | a format, sound or topic is rising and the operator asks whether to enter | turning one idea into four formats (`repurpose-matrix`) |
| 7 | `repurpose-matrix` | per-platform adaptation plan | one idea must ship to more than one platform | depth in a single platform's mechanics (the platform skill) |
| 8 | `telegram-channel` | post + cadence plan | the asset ships to Telegram, or channel trust and cadence are the question | the other three platforms' mechanics |
| 9 | `tiktok-playbook` | shooting brief | the asset ships to TikTok | caption-and-link distribution (`telegram-channel`) |
| 10 | `youtube-playbook` | title, thumbnail, description, upload settings (bound to `retention-script`'s beat names) | the asset ships to YouTube, Shorts or long-form | the beat order inside the video (`retention-script`) or the other three platforms' mechanics |
| 11 | `threads-playbook` | post + reply plan | the asset ships to Threads | video-first mechanics (`tiktok-playbook`) |
| 12 | `content-analytics` | diagnosis + next experiment | numbers came back and the operator cannot say why they moved | deciding what to make next (`content-operator`, stage 2) |
| 13 | `publishing-ops` | approved queue entry | an asset passed every check and awaits a human yes | writing or checking the asset |
| 14 | `platform-specs` | pass/fail on a draft | any draft is about to leave the pack | judging whether the draft is good (`brand-voice`, `hook-engine`) |

Two rows can fire for one asset — `platform-specs` and `brand-voice` both run at stage 5, and both
report independently. If they disagree, the constraint check wins: a limit is a platform fact, a
voice rule is the channel's own. Never let a voice rule talk a draft past a hard limit.

## The calendar

The week's shape is a design choice of this pack, not a platform fact. It exists because research,
production and measurement compete for the same hours, and because a variable that changes while
another is still unmeasured cannot be read.

| Day | Stage | What leaves the day |
|---|---|---|
| Monday | 1 research | the week's candidate ideas, each with a verbatim or trend citation |
| Tuesday | 2 angle, 3 hook | one chosen angle, its hook block |
| Wednesday | 3 script | the beat sheet, body locked |
| Thursday | 4 adapt | one native asset per target platform |
| Friday | 5 check, 6 approve | passed assets; a human-approved queue entry |
| Saturday | 6 publish window | the queue goes out on the operator's schedule, human-gated |
| Sunday | 7 measure | the previous week's diagnosis and one experiment for next Monday |

Three rules hold the shape, and they are rules about attribution rather than about days:

- **One format per week is tested, never two at once.** If a week changes both the hook style and
  the posting time, the result belongs to neither.
- **Measurement reads a week that is already closed.** Sunday's diagnosis covers output that has
  had time to accumulate; it never reads the assets approved on Friday.
- **A stage that slips moves the whole chain, not the seams.** Compressing stages 5 and 6 is how an
  unchecked or unapproved asset reaches the queue.

Batching is allowed inside a stage, not across stages: three hooks on Tuesday is fine, three hooks
and three scripts interleaved is not, because the script hides whether the hook or the body failed.
When the operator runs more than one channel, each channel keeps its own calendar and its own
measured variable.

## Handoff contract

Each stage returns an artifact in the schema `references/weekly-loop.md` defines, and the operator
carries it to the next stage. An artifact missing its schema fields is not a handoff; the stage is
not done.

| From | Artifact | The next stage needs from it |
|---|---|---|
| `audience-research` | audience brief | the verbatim lines an angle can be built on |
| `trend-radar` | trend card | the go/no-go and the latency window, so adapt can decide the format |
| stage 2 | chosen angle | one sentence of angle plus the evidence it rests on |
| `hook-engine` | hook block | three layers (spoken, on-screen, visual) that the body must pay off |
| `retention-script` | beat sheet | the beats, each labelled with the promise it closes |
| `repurpose-matrix` | adaptation plan | per platform: what stays, what is rebuilt, what is dropped |
| platform skill | native asset | the draft `platform-specs` will check |
| `platform-specs` | limit report | fail items with the offending span and the limit's key |
| `brand-voice` | voice report | fail items with the rule and the quoted span |
| `publishing-ops` | queue entry | approver, schedule, and the asset revision that was approved |
| `content-analytics` | diagnosis | the one variable next week will test |

The operator's own output is the filled calendar plus the stage pointer: which stage is open, which
artifact it expects, and what is still missing. Nothing else is the operator's to produce.

## Failure modes

| Symptom | Cause | Fix |
|---|---|---|
| Two skills produced the same artifact | router table was bypassed and each stage guessed | re-read the table; one row per job, and the wrong-choice column names the other row |
| The week's result cannot be attributed | two variables changed at once | hold one variable per week; the calendar rule exists for this |
| Stage 5 keeps failing the same asset | the angle is unworkable, not the execution | go back to stage 2 and pick another angle |
| A draft reaches the queue unchecked | stage 5 and 6 were compressed into one day | restore both stages; a human approval is not a limit check |
| Every stage output is prose with no fields | stages ran without their artifact schema | reload `references/weekly-loop.md` and fill the fields before handing off |
| The operator runs all 14 skills in a week | route confusion, not thoroughness | only the rows whose "fire when" is true this week run |
| Measurement compares two different weeks | the calendar rolled forward before the read | measure the closed week, name the week in the diagnosis |

## References

- `references/weekly-loop.md` — open when running a week: the 7-stage checklist, per-stage
  completion criteria, and the artifact schema each stage hands forward.

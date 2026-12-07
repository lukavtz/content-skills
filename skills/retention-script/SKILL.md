---
name: retention-script
description: >-
  Builds the structure that holds a viewer to the end and then to the next action: a beat sheet
  where every beat carries a time budget, the loop it opens or closes, the on-screen change, a
  retention target, and the seam where viewers are most likely to leave. Run when the hook exists
  and the order does not; when a video keeps dying at the same second; when a 60-second idea has
  to be cut to 30 or stretched to ten minutes; or when a long-form script needs its structure
  audited beat by beat. Not for writing the opening line (that is `hook-engine`) and not for
  ranking mechanics or packaging (that is `tiktok-playbook` or `youtube-playbook`).
license: MIT
metadata:
  version: 0.1.0
  platforms: [tiktok, youtube, telegram, threads]
  updated: 2026-12-07
---

# Retention script

A viewer does not leave at a random second. They leave at a seam: the moment the current question is answered; the moment a new claim arrives with no debt attached to it; the moment the format stops changing. At each seam the viewer's reason to stay expires and has to be renewed. Energy does not renew it. A louder cut over an answered question accelerates the exit, because the viewer now holds a completed thought and a reason to stop.

Retention is a placement problem. Find where the seams fall, put an unpaid debt on the far side of each one, and change what is on screen at the same second. The beat sheet below does that explicitly: one row per beat, one seam risk per row, one target per row.

Two rules follow from the mechanism:

- A beat exists to do one job: open a debt, hold one open, or pay one. A beat that does two jobs hides a seam inside itself, and no row can name where the viewer left.
- A re-hook is a new debt, not a louder sentence. "But that is not the strange part" is a debt. "And it gets even crazier" is energy.

## When this fires

- The hook is written and the body has no order beyond "the points".
- A video loses viewers at a repeatable second, and the draft reads fine at that second.
- One idea has to exist at two lengths, and the short version must not be the long version cut.
- A long-form script is being planned and its beats are chapters, not debts.
- A finished video gets a comment pileup of "where is the rest", or the drop at the ask is worse than the drop in the middle.

Not for the opening line: that is `hook-engine`, and its output is the first input here. Not for packaging, distribution or ranking mechanics: that is `tiktok-playbook` for the feed and `youtube-playbook` for Shorts and long-form. This skill decides the order and the cost of every second after the open.

## Inputs

| Input | Where it comes from | Missing? |
|---|---|---|
| the promise the video makes | `hook-engine` output, or the idea's strongest element | write the hook first; a beat sheet without a promise has no payoff to place |
| the material: proof, examples, numbers, the demonstration | the operator, the source, the channel's own work | cut beats rather than invent proof; a beat with no material is padding |
| target runtime | the brief; for long-form, `youtube-playbook` sets the production bracket | derive from the number of debts (Length discipline) |
| voice profile | `brand-voice` output, `voice.md` | run `brand-voice` before drafting lines |
| the channel's own retention reads | `content-analytics` or the platform's native retention graph | start from the seam inventory and let the next upload confirm it |

## The beat sheet

Fill the template in `references/beat-sheet-template.md`. Read `references/seam-signals.md` when a retention graph is available, so seam placement starts from evidence instead of the table alone. Every row carries six fields:

| Field | Holds | Completion criterion |
|---|---|---|
| Beat | the job, named: debt, stake, proof, re-hook, payoff, landing | the name is a verb or a debt, never a topic |
| Time budget | start and end of the beat in the declared runtime | the rows sum to the runtime with no gaps |
| Loop | opens a debt, holds one, or closes one, and which | no beat closes a loop it did not open without naming the close |
| Retention target | HOLD, CONCEDE or RECOVER (below) | one target per row, justified by where the seam sits |
| On-screen change | what the eye gets at the beat's first second | each beat differs from the previous in framing, place, object or register |
| Risk at this seam | the specific reason a viewer leaves at the beat's end | names one of the six seams in the inventory |

Targets are relative, not percentages. A percentage target is a claim about the platform and the channel, and it has no source until the channel's own analytics supplies one.

- **HOLD** — the seam must be flat: no step down across the beat boundary.
- **CONCEDE** — a controlled drop is accepted here because this is the cheapest place, or because the next beat immediately wins the viewer back. Concede only where a second debt is already open.
- **RECOVER** — the beat must flatten the following interval by placing a new debt, so the loss after it is smaller than the loss before it.

Times below are arithmetic on the declared runtime. They are design allocations, not platform measurements; no platform limit or benchmark is implied by them.

### 30 seconds — six beats

| Beat | Time | Loop | Target | On-screen change | Risk at this seam |
|---|---|---|---|---|---|
| 1 Debt | 0:00–0:03 | opens the promise's question | HOLD | frame one already shows the end state | S1: the promise sounds generic |
| 2 Stake | 0:03–0:08 | opens a second question: what it cost | HOLD | cut to the object, number or receipt | S2: the first question feels answered |
| 3 Partial answer | 0:08–0:14 | closes the stake question, opens the turn | CONCEDE | new place, new artifact, new shot type | S3: two beats in the same frame |
| 4 Complication | 0:14–0:21 | opens the countercase | HOLD | hands on the thing, the demonstration | S4: a claim with no debt attached |
| 5 Payoff | 0:21–0:27 | closes the main question | HOLD | the before and the after in one frame | S5: the answer is visible early |
| 6 Landing | 0:27–0:30 | closes the last sub-loop, points to the next video | RECOVER | end frame that re-reads frame one | S6: the ask arrives as a new topic |

### 60 seconds — eight beats

| Beat | Time | Loop | Target | On-screen change | Risk at this seam |
|---|---|---|---|---|---|
| 1 Debt | 0:00–0:04 | opens the promise's question | HOLD | end state in frame one | S1 |
| 2 Promise and proof stub | 0:04–0:10 | holds the debt, promises one proof | HOLD | the proof appears on screen, unnamed | S2 if the promise is restated instead of advanced |
| 3 First proof | 0:10–0:18 | closes the proof stub | CONCEDE | the evidence in close-up | S3 |
| 4 Re-hook | 0:18–0:24 | opens the second question | HOLD | change of place or speaker | S4 |
| 5 Escalation | 0:24–0:34 | holds the second debt, raises the stake | HOLD | comparison, two things in frame | S3 |
| 6 Countercase | 0:34–0:42 | opens and closes the objection | CONCEDE | the objection written on screen | S5 if the answer is telegraphed |
| 7 Payoff | 0:42–0:52 | closes the main question | HOLD | the result, still and clear | S5 |
| 8 Landing | 0:52–1:00 | closes the loop, names one next action | RECOVER | end frame, single line | S6 |

### Long-form, 8–12 minutes

The long-form shape uses the same beat names as the 30-second sheet, at macro scale. This skill owns the canonical beat sheet: `youtube-playbook` owns packaging, titles, thumbnails, CTR and upload mechanics, and binds its long-form briefs to these beat names instead of forking a second structure. Chapters, if used, sit on beat boundaries — a chapter that cuts through a beat hides the seam.

Scaled to a ten-minute runtime, eleven beats:

| Beat | Time | Loop | Target | On-screen change | Risk at this seam |
|---|---|---|---|---|---|
| 1 Cold open | 0:00–0:20 | opens the promise's question | HOLD | the strongest frame in the video | S1 |
| 2 Promise and roadmap | 0:20–0:50 | holds it, names the debts to be paid | HOLD | the map of the video as text | S2 if the roadmap restates instead of adding a debt |
| 3 Act I setup | 0:50–1:50 | opens the case's first question | HOLD | new scene, new evidence | S3 |
| 4 Act I payoff | 1:50–2:40 | closes it, opens the consequence | CONCEDE | the artifact that proves it | S2 |
| 5 Re-hook I | 2:40–3:00 | opens the central question | HOLD | interruption: new speaker or place | S4 |
| 6 Act II proof | 3:00–5:00 | holds the central debt with evidence | CONCEDE | a change every beat inside this block | S3, the longest exposure |
| 7 Countercase | 5:00–6:20 | opens and answers the strongest objection | HOLD | the objection in the subject's words | S4 if the objection is a straw man |
| 8 Act II payoff | 6:20–7:20 | closes the proof, opens synthesis | CONCEDE | the comparison, side by side | S5 |
| 9 Re-hook II | 7:20–8:00 | opens the final question | HOLD | register or place change | S4 |
| 10 Act III payoff | 8:00–9:30 | closes the promise | HOLD | the result at full clarity | S5 |
| 11 Landing | 9:30–10:00 | closes all loops, names the next video | RECOVER | next-video frame or end card | S6 |

A block longer than the others (Act II proof here) needs its own internal debts. The table's rows are the macro seams; each macro beat still obeys the same rule inside itself. YouTube's only official retention unit is the 30-second intro — share still watching after the first 30 seconds — plus spike and dip events, with monotone decline as the documented default (`../../docs/research/youtube.md`, section 4). That boundary falls inside beat 2, so beat 2 must carry an open debt across it; a low intro read is S2 or S4, not a thumbnail problem.

## Seam inventory

Six seams account for where viewers leave. Each has a metric signature — the shape it leaves on the audience-retention graph — and a fix. Read the graph with `references/seam-signals.md` before deciding which one you are looking at; two different seams can drop at the same second of two different videos.

| # | Seam | Sits at | Signature | Fix |
|---|---|---|---|---|
| S1 | Hook handoff: the opening promise stops being new | the first beat after the hook | near-vertical cliff in the opening buckets, then a shelf | put the stake in the first beat instead of restating the promise; make frame two show a different thing from frame one |
| S2 | First answer: the question that brought them in gets resolved | the beat where the first debt closes | vertical cliff, then a flat interval | open the next debt before the answer lands, so the close is also an open |
| S3 | Format stall: the video keeps the same shape | any two consecutive beats in the same framing, place or register | long, even diagonal, no single step | one on-screen change per beat: new object, new place, new shot size, new voice register |
| S4 | Claim without debt: a fact the viewer did not ask for | the beat boundary where a new claim starts | visible step down at the boundary, then partial recovery | attach the claim to the debt still open: say why it matters to the unanswered question before stating it |
| S5 | Pre-payoff sag: the ending is visible before it arrives | the interval just before the payoff | slope steepens, the payoff line gets a small uptick | withhold one detail until the payoff line; do not preview the answer in the setup |
| S6 | The ask: the follow, save, share or subscribe | the last beat | cliff at the ask, replay line flat | make the action the continuation of the payoff; one ask only (The ending) |

A cliff at one second is a decision; a slope over many seconds is accumulation. The fix follows: a cliff is placed wrongly, a slope is missing a change. Never answer a cliff with more energy.

## The ending

Land the payoff, then earn one next action. In that order, in the same beat, with nothing between them. The payoff is the last thing the promise owns; the action is the first thing that continues the loop.

Choose the action from what the video gave, never from a checklist:

- taught a procedure → save, because the viewer will need the steps later;
- showed a result → the next video in the chain, by name;
- argued a position → reply with their case;
- named a shared experience → send it to the person it describes.

Rules that decide the ending:

- **One ask.** Never stack follow + like + comment + share + subscribe + link. The five-CTA pileup is forbidden: each ask demands a separate decision, the last one read wins, and the pileup itself signals that the content is over, so it accelerates the exit it was meant to prevent.
- **No new topic after the payoff.** If the last line introduces something the video did not promise, it is a second video, not an ending.
- **The delete test.** Remove the ask and read the last ten seconds. If the ending still stands and loses nothing, the ask was bolted on — move it inside the payoff or drop it.
- **The continuation test.** The ask must be the answer to "what would I do next if I were this viewer", and the payoff has to make that obvious.
- **Loop instead of asking, in the feed.** Where a replay is worth more than a follow, end on the frame that re-reads frame one, so the restart is the natural next action. A loop-back is an ending, not a trick: it works only when frame one and the last frame form one sentence.

## Length discipline

Completion rate and total watch time pull against each other. Every second added enlarges the numerator — the watch time of everyone still present — and shrinks the share of viewers who reach the end, because each further second is another opportunity to leave. For a fixed idea the product of the two peaks before either extreme: too short and the idea is not paid off, too long and the last third is watched by almost no one while the first third gets no more time than it would in a shorter cut.

Decide length by debts, not by a duration target:

1. Count the debts the idea can open and pay with the material in hand.
2. Give each debt the beats it needs to be opened, held and paid.
3. Cut the runtime to the beats. Do not pad to reach a length and do not delete a debt to reach a shorter one.
4. If a beat has no debt and no proof, delete it. It is the only kind of length that never pays.

The pack's measured tradeoff lives in `../../docs/research/growth-loops.md` (section 3, retention structure) and `../../docs/research/tiktok.md` (section 2, video length vs completion). Two findings there decide the shape, not the number:

- Median views rise with length while engagement per view peaks in a short bucket: an 8.0M-video 2026 measurement puts engagement at 6.00% for 15–30 s and median views at 11,136 for 120–180 s. Both are cross-brand correlations, so length buys reach only where completion survives it.
- A monotone decline is the null: only a change in slope carries information. A retention number with no comparison to same-length uploads is not a diagnosis.

Take any percentage from those files or from the channel's own analytics; until then the script carries none. State the plan structurally: which debts, which order, which seams, which targets.

## Worked example

A 30-second video: why the newsletter moved from daily to weekly. The operator has the hook (the first send after the change lost replies), one receipt, and the reason.

| Beat | Time | Loop | Target | On-screen change | Risk |
|---|---|---|---|---|---|
| 1 Debt | 0:00–0:03 | opens: what the move cost | HOLD | the reply count on screen, falling | S1 |
| 2 Stake | 0:03–0:08 | opens: which number moved | HOLD | the dashboard, one line highlighted | S2 |
| 3 Partial answer | 0:08–0:14 | closes the dashboard question, opens why | CONCEDE | cut to the editor's screen | S3 |
| 4 Complication | 0:14–0:21 | opens: the daily send was the problem, not the writing | HOLD | two drafts, same story, different days | S4 |
| 5 Payoff | 0:21–0:27 | closes: weekly, with the rule for what counts as urgent | HOLD | the rule as one line on screen | S5 |
| 6 Landing | 0:27–0:30 | closes, points to the next video on cadence | RECOVER | end frame repeating the rule | S6 |

The operator ran the delete test on the landing: without the "next video" line the ending still stands, but the viewer has nowhere to go, so the line stays as a continuation, not a new ask. No follow-plus-like-plus-share sentence is added; the ask is a single pointer to the next video.

## Failure modes

| Symptom | Cause | Fix |
|---|---|---|
| Every beat is a cliffhanger and the video feels like noise | debts were placed without payoffs | alternate: one open, one pay, one open |
| Retention is flat, then falls off a shelf in the middle | format stall inside a long beat | split the beat and give each half a distinct on-screen state |
| Viewers leave exactly at the first answer | S2: the answer closed the only debt | open the next debt before this one closes |
| Viewers leave just before the payoff | S5: setup previewed the answer | move one detail out of the setup and into the payoff line |
| The ending tests worse than the middle | S6: the ask is a new topic, or several asks | one action, chosen from what the video gave; delete the rest |
| A cut-down version loses more than its length explains | a debt was cut, not a beat | cut beats that hold, keep every open and every close |
| The long-form brief disagrees with the beat names here | a second structure was invented | use this beat sheet as canonical and let the playbook add packaging only |
| Nobody can say which seam a drop belongs to | the graph was read as one number, not a shape | open `references/seam-signals.md` and classify before editing |

## References

- `references/beat-sheet-template.md` — copy and fill for each shape; start every video here.
- `references/seam-signals.md` — read before diagnosing the audience-retention graph (Seam inventory).

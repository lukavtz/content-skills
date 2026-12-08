# Beat sheet — literal fill-in

One table per video. Copy the block for the shape that matches the declared runtime, delete the
others, and replace every `<...>`. A row with a placeholder left in it is an unfinished beat.

Every time is `m:ss` from the video's first frame. The rows must sum to the runtime with no gap
and no overlap. Times are design allocations on the declared runtime; they are not measured
retention and they carry no platform claim.

## Header

```markdown
---
title: <working title, or the promise in one line>
runtime: <m:ss>
shape: <30 | 60 | long>
promise: <the question the hook opened, in the hook's words>
payoff_beat: <beat number where the promise closes>
ask: <one action: save | follow | next-video | reply | share>
canonical_beats: retention-script
---

## Debts
| # | opened at beat | closed at beat | what the viewer is waiting for |
|---|---|---|---|
| D1 | <n> | <n> | <the question> |
| D2 | <n> | <n> | <the question> |

## Beats
| # | beat | time | loop | target | on-screen change | risk at this seam |
|---|---|---|---|---|---|---|
| 1 | <verb or debt name> | <m:ss–m:ss> | opens D1 | HOLD | <what the eye gets at the first second> | <S#> + <why here> |
| 2 | | | | | | |
| 3 | | | | | | |
| 4 | | | | | | |
| 5 | | | | | | |
| 6 | | | | | | |

## Seam audit
| seam | is it present at a beat end? | beat | fix applied |
|---|---|---|---|
| S1 hook handoff | <yes/no> | <n> | <what changed> |
| S2 first answer | | | |
| S3 format stall | | | |
| S4 claim without debt | | | |
| S5 pre-payoff sag | | | |
| S6 the ask | | | |

## Ending check
- one ask only: <yes/no>
- ask is the continuation of the payoff: <yes/no>
- delete test: <what the last ten seconds do without the ask>
- loop-back, if the feed rewards replays: <yes/no + last frame vs frame one>

## Length check
- beats with a debt and proof: <n>
- beats deleted in this pass: <n>
- runtime moved by: <±m:ss, and which debt why>
```

## 30-second skeleton

```markdown
| # | beat | time | loop | target | on-screen change | risk |
|---|---|---|---|---|---|---|
| 1 | Debt | 0:00–0:03 | opens D1 | HOLD | end state in frame one | S1 |
| 2 | Stake | 0:03–0:08 | opens D2 | HOLD | the object or receipt | S2 |
| 3 | Partial answer | 0:08–0:14 | closes D2, opens D3 | CONCEDE | new place or artifact | S3 |
| 4 | Complication | 0:14–0:21 | holds D3, opens D4 | HOLD | the demonstration | S4 |
| 5 | Payoff | 0:21–0:27 | closes D1 and D4 | HOLD | before and after in one frame | S5 |
| 6 | Landing | 0:27–0:30 | closes D3, points to next | RECOVER | end frame re-reads frame one | S6 |
```

## 60-second skeleton

```markdown
| # | beat | time | loop | target | on-screen change | risk |
|---|---|---|---|---|---|---|
| 1 | Debt | 0:00–0:04 | opens D1 | HOLD | end state in frame one | S1 |
| 2 | Promise and proof stub | 0:04–0:10 | holds D1, opens D2 | HOLD | the proof, unnamed | S2 |
| 3 | First proof | 0:10–0:18 | closes D2 | CONCEDE | evidence in close-up | S3 |
| 4 | Re-hook | 0:18–0:24 | opens D3 | HOLD | change of place or speaker | S4 |
| 5 | Escalation | 0:24–0:34 | holds D3, opens D4 | HOLD | comparison, two things in frame | S3 |
| 6 | Countercase | 0:34–0:42 | opens and closes D5 | CONCEDE | the objection on screen | S5 |
| 7 | Payoff | 0:42–0:52 | closes D1, D3, D4 | HOLD | the result, still and clear | S5 |
| 8 | Landing | 0:52–1:00 | closes D5, names one action | RECOVER | end frame, single line | S6 |
```

## Long-form skeleton (10-minute reference; scale proportionally)

```markdown
| # | beat | time | loop | target | on-screen change | risk |
|---|---|---|---|---|---|---|
| 1 | Cold open | 0:00–0:20 | opens D1 | HOLD | strongest frame in the video | S1 |
| 2 | Promise and roadmap | 0:20–0:50 | holds D1, names D2–D4 | HOLD | the debts as text | S2 |
| 3 | Act I setup | 0:50–1:50 | opens D2 | HOLD | new scene, new evidence | S3 |
| 4 | Act I payoff | 1:50–2:40 | closes D2, opens D3 | CONCEDE | the artifact that proves it | S2 |
| 5 | Re-hook I | 2:40–3:00 | opens D4 | HOLD | new speaker or place | S4 |
| 6 | Act II proof | 3:00–5:00 | holds D4 | CONCEDE | change at every internal beat | S3 |
| 7 | Countercase | 5:00–6:20 | opens and closes D5 | HOLD | the objection in their words | S4 |
| 8 | Act II payoff | 6:20–7:20 | closes D3, opens D6 | CONCEDE | comparison, side by side | S5 |
| 9 | Re-hook II | 7:20–8:00 | opens D7 | HOLD | register or place change | S4 |
| 10 | Act III payoff | 8:00–9:30 | closes D1, D4–D7 | HOLD | result at full clarity | S5 |
| 11 | Landing | 9:30–10:00 | closes all, names next video | RECOVER | next-video frame | S6 |
```

Chapters, where the platform supports them, are set on beat boundaries only. `youtube-playbook`
owns packaging and chapter metadata; the beat names and boundaries come from this file.

## Filled example

```markdown
---
title: why the newsletter moved from daily to weekly
runtime: 0:30
shape: 30
promise: the move cost replies and the count explains it
payoff_beat: 5
ask: next-video
canonical_beats: retention-script
---

## Debts
| # | opened | closed | what the viewer waits for |
|---|---|---|---|
| D1 | 1 | 5 | what the move cost |
| D2 | 2 | 3 | which number moved |
| D3 | 3 | 6 | why the daily send was the problem |
| D4 | 4 | 5 | the rule for what counts as urgent |

## Beats
| # | beat | time | loop | target | on-screen change | risk |
|---|---|---|---|---|---|---|
| 1 | Debt | 0:00–0:03 | opens D1 | HOLD | reply count falling | S1, generic promise |
| 2 | Stake | 0:03–0:08 | opens D2 | HOLD | dashboard, one line lit | S2 |
| 3 | Partial answer | 0:08–0:14 | closes D2, opens D3 | CONCEDE | the editor's screen | S3 |
| 4 | Complication | 0:14–0:21 | opens D4 | HOLD | two drafts, two days | S4 |
| 5 | Payoff | 0:21–0:27 | closes D1, D4 | HOLD | the rule as one line | S5 |
| 6 | Landing | 0:27–0:30 | closes D3, names next | RECOVER | end frame repeats the rule | S6 |
```

## Rejecting a sheet

Reject and refill when any of these is true:

- two consecutive rows share an on-screen state;
- a row's loop field is blank, or closes a debt with no opening row;
- the times sum to more or less than the runtime;
- more than one row carries the ask;
- the last row names a topic the promise did not cover.

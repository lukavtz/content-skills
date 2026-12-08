# Reading the audience-retention graph

The graph plots share of viewers still present against time. Every platform that reports it draws
the same information: one curve per video, sampled into buckets. What changes between platforms is
the sampling and the labels, not the shapes. Read shapes, not single numbers.

Two questions decide every diagnosis:

1. **Is the loss a cliff or a slope?** A cliff is a decision made at one instant; a slope is
   accumulation across an interval.
2. **What sits on the far side of the point where it happens?** A cliff into a held debt is not the
   same event as a cliff into a restatement.

## The two shapes

| Shape | Reads as | Cause | Fix direction |
|---|---|---|---|
| **Cliff** — near-vertical drop inside one or two buckets, then a shelf | a single decision at a known second | a seam was crossed with nothing owing: the promise was answered, a claim arrived with no debt, the ask landed | move the debt, not the edit: put the next open before the close |
| **Slope** — steady diagonal across many buckets, no single step | continuous erosion | the format stopped changing; the same framing, place or register held too long | insert an on-screen change per beat before touching the script's claims |
| **Shelf** — flat interval after a cliff | the viewers who stayed are content | the seam is past and the debt is holding | leave it alone; a flat interval is the proof a hold-target worked |
| **Uptick** — the curve rises | viewers are rewinding, or the platform is re-serving | a loop-back at the end, or a reward moment inside the body | keep it; a rise before the payoff usually means the ending was visible and they rewatched to check |

A video with a single cliff and long shelves is structured. A video with a smooth diagonal and no
steps has no seams placed at all, and its total loss is larger for the same first-seconds number.

## Cliff at second N

A cliff is located evidence: something at second N ended a reason to stay. Classify it with the
seam inventory in the skill body before editing:

| Where the cliff falls | Seam | What to look for in the draft at that second |
|---|---|---|
| the first beat after the hook | S1 hook handoff | the promise is restated instead of advanced; frame two looks like frame one |
| the beat where the first debt closes | S2 first answer | the answer lands and no new debt is open |
| any beat boundary in the middle | S4 claim without debt | a new claim starts without a stated link to the open debt |
| the interval just before the payoff | S5 pre-payoff sag | the setup previews the answer; there is no withheld detail |
| the last beat | S6 the ask | more than one ask, or the ask introduces a new topic |

Two rules for cliffs:

- **Do not add energy.** A recut, a zoom, or a louder line at second N changes the shape of the
  cliff into the shape of a slightly later cliff. The debt is what was missing.
- **Move one event, not the whole beat.** Relocate the next open to land a few seconds before the
  cliff, or move the closing detail later. The script usually needs one line moved, not a rewrite.

## Gradual slope

A slope has no single cause, so no single edit fixes it. Measure the interval, not the second:
take the width of the steepest stretch, list every beat that falls inside it, and count the distinct
on-screen states. If the count is lower than the number of beats, the fix is a change per beat; if
the count matches, the slope is a series of small answer-events and the fix is to hold one debt
across the whole stretch instead.

The slope's steepness is also a length signal. A steep diagonal that starts straight after the first
payoff says the video has already paid what it promised and is now earning nothing; see Length
discipline in the skill body.

## What the graph cannot tell you

- **Why** anyone left. The curve reports presence, not reason. The seam table maps presence to
  plausible causes; only the next upload's experiment confirms one.
- **Whether the number is good.** A share-of-viewers curve has no target until the channel has its
  own history, or until a file under `../../../docs/research/` supplies a documented benchmark for
  that platform.
  Never import a percentage from another channel or another platform.
- **Whether an edit caused the change.** Buckets are coarse and the sample is one upload. Change one
  structural thing at a time, or the next curve cannot be attributed.

## Procedure

1. Note the runtime and the bucket width the platform reports, so seconds and buckets are not
   confused.
2. Mark every shelf. Shelves are the beats that held; they are the model for the beats that did not.
3. Classify each drop as cliff or slope, and record its start second.
4. Map each drop to a beat in the sheet by its time budget. A drop that lands mid-beat means the
   beat hides a seam inside itself and should be split.
5. Name the seam and the fix, one per drop, in the sheet's seam audit table.
6. Change one structural fix. Re-read after the next upload.

Record the classification in the sheet rather than in prose; a drop with no named seam is not a
diagnosis.

# Trend card template

One card per candidate per platform. Copy the block, fill every field, no blanks. A card is
the audit record: six months later it must explain the decision without the person who made it.

## The block

```
candidate:      <short label, unique per card>
trend:          <format, sound, hashtag, or moment in one line>
platform:       telegram | tiktok | youtube | threads
surface:        <where the signal came from, named precisely>
first observed: surface <YYYY-MM-DD HH:MM TZ> / me <YYYY-MM-DD HH:MM TZ> / gap <N>h
stage:          emerging | peak | decaying
half-life:      <N>h, from <own log entry or "no history" — a first ride gets no number>
window left:    <N>h - <N>h elapsed = <N>h
fit:            <the voice.md rule or sample it extends, or NONE>
audience hook:  <the language-bank term or pain it touches, or NONE>
entry cost:     <shots and minutes> + <writing minutes> + <asset clearing minutes> + <approval> = <N>h
residue:        <the position, method, or running joke it leaves behind, or NONE>
follow-through:<the normal post that follows, and its reach against the median, filled after publish>
decision:       GO | NO-GO
reason:         <one reason code, then the sentence that justifies it>
```

## Allowed values

- `platform` — exactly one of the four pack platforms. Multi-platform versions are separate
  cards; the same format can be decaying on one and unopened on another.
- `stage` — `emerging`, `peak`, `decaying`. No "rising", no percentages, no "hot". If you
  cannot place it from the composition signals in `../SKILL.md`, write `decaying`.
- `decision` — `GO` or `NO-GO`. Anything else is a card that was not finished.
- `fit`, `audience hook`, `residue` — a named rule, term, or artifact, or the literal `NONE`.
  `NONE` in any of them forces `NO-GO`; a vibe is not a value.
- `half-life` — hours, plus the source of the figure. The source is either a logged stage
  transition on your own channel or `no history`, which caps the card at `peak` eligibility.

## Reason codes

Use one, then the sentence. The code makes NO-GO cards countable; the sentence makes them
readable.

| Code | Fires when | Typical sentence |
|---|---|---|
| `FIT-VOICE` | Q1 failed — the format requires a register voice.md bans | "the format only works deadpan and our voice rule forbids deadpan delivery" |
| `FIT-AUDIENCE` | Q2 failed — the trend's word or pain is absent from the language bank | "no one in 400 comments has used the term; it belongs to a different niche" |
| `TIME-COST` | Q3 failed — entry cost exceeds window left | "16h of shooting against 9h of window, before approval" |
| `NO-RESIDUE` | Q4 failed — the post shows the format, not a method | "a viewer learns the sound, nothing about how we work" |
| `DECAY` | stage is decaying, or uncertain and read as decaying | "originators left, comments are corrections" |
| `SAFETY` | the moment is a tragedy, disaster, or a divisive event ridden for reach | "riding this as reach is the cost, not the benefit" |
| `ALREADY-CLOSED` | the candidate has a kept NO-GO card | "closed 2026-11-30 for TIME-COST; nothing changed" |

`SAFETY` outranks everything. It is the one reason that also has to be reported to the
operator in plain words, because the reel of it ending up in a queue is the failure mode.

## The audited pair

Keep the two cards side by side when a ride goes wrong, so the diagnosis has a reference:

```
candidate:      sound-a-ride            candidate:      sound-a-original
platform:       tiktok                  platform:       tiktok
stage:          peak                    stage:          n/a (own format)
fit:            NONE                    fit:            "one thing in one sentence"
residue:        NONE                    residue:        the method, demonstrated
decision:       NO-GO                   decision:       GO
reason:         NO-RESIDUE — shows     reason:         all four pass; no window
                the sound, not the method
```

The right-hand column is the point of the template: most `NO-RESIDUE` and `DECAY` cards can
be converted into a GO by removing the dependency on someone else's asset. Convert before
arguing about the stage call.

## Fill-time checks

- Both timestamps present, and the gap is arithmetic between them.
- `window left` shows the subtraction, and may be negative.
- `fit`, `audience hook`, `residue` reference something that exists on disk or in a log.
- `reason` present on every card, including GO — a GO without a reason is luck, not a decision.
- `follow-through` left blank until the normal post publishes; then filled with the number
  and the median it was compared against.
- Cards are kept, not overwritten. A revised card is a new row with the old one still there.

# Adaptation worksheet

One worksheet per idea, not per platform. Fill every field; a blank is an output that was not
adapted. The last block is the `adaptation_plan` that stage 4 of `content-operator` expects, so
copy it rather than rewriting it from memory.

```
idea:            <short label, unique per worksheet>
source:          <path, link, or "operator brief">
source form:     channel post | short video | long video | text post | research brief | other
targets:         <platform, ...>   order by measured production cost, highest first
why these:       <for each target, the element it can carry that the others cannot>
```

## Element inventory

`source span` is a quote or a line range from the source. A held element with no span is `NONE`.
An absent element stays absent; it is not invented to fill the matrix.

```
claim:      present | absent    span: <...>
evidence:   present | absent    span: <...>   counts: <what the number counts>
example:    present | absent    span: <...>   named subject: <...>
story:      present | absent    span: <...>   the turn: <...>
punchline:  present | absent    span: <...>
```

If evidence is absent, the claim is stated as an opinion on every target and says so. If the
example is absent, it is dropped from every target. Write that decision here:

```
demotions:  <claim stated as opinion — yes/no>   <example dropped — yes/no>
```

## Per target

One block per platform. `unit` comes from `platform-native-units.md`; there is no "short version".

```
platform:        telegram | tiktok | youtube | threads
unit:            <the thing this audience reads first, in one clause>
carries:         <the element this target takes that no other target takes>
stays:           [<element or attribute>]
rebuilt:         [<element>, and how>]
dropped:         [<element>, and why the unit cannot carry it>]
first glance:    <what the audience meets before the idea>
hook owner:      hook-engine
hook sentence:   <the sentence hook-engine returned — verbatim>
hook element:    <claim | evidence | example | story | punchline>
hook variant of another target: <no, always no>
ask:             <the one native ask, or NONE>
```

Rules for the block:

- `rebuilt` and `dropped` are both non-empty. Two target blocks with nothing dropped are one
  block with a platform name attached.
- `hook sentence` is never the same string as another target's. The claim may repeat; the sentence
  may not.
- `first glance` names a surface fact — a block, a frame, a package, a statement — not an
  adjective.

## Cross-post tell pass

One row per tell per target. `removed` records the action; `absent` records that the tell never
appeared. `present` without a removal line means the asset is not finished.

```
target: <platform>
  watermarked:      absent | removed: <how> | present
  frame shape:      absent | removed: <how> | present
  caption read aloud: absent | removed: <how> | present
  text for another screen: absent | removed: <how> | present
  foreign mechanics: absent | removed: <how> | present
  medium assumptions: absent | removed: <how> | present
  shared opening sentence: absent | removed: <how> | present
  stacked asks:     absent | removed: <how> | present
  stranger test:    pass | fail — <the phrase a reader could use to name the source>
```

The stranger test is the gate: a reader who follows one platform only must not be able to say which
platform the asset came from. A failure names the phrase that gave it away, and the phrase is
edited out, not hidden.

## Ordering record

```
cost order:      <platform: <N>h from the production log>, ...
source of truth: <the target whose asset already exists, or NONE>
strict first:    <the highest-cost target, and the outcome of its stand-alone test>
stop condition:  <the idea failed the strict target — yes/no>
```

If `stop condition` is yes, the remaining formats are not produced. Record the reason, keep the
failed asset, and do not spend the cheap formats on it.

## Hand-off block

This is the stage 4 artifact. One entry per target, no prose.

```yaml
adaptation_plan:
  - platform: <telegram|tiktok|youtube|threads>
    asset: <path or inline draft ref>
    stays: [<element>]
    rebuilt: [<element>]
    dropped: [<element>]
```

Fails the hand-off when: an entry has no rebuilt element, a target from `targets` is missing, or
two entries point at the same asset.

## Kept record

Keep the worksheet after the week closes. Fill the comparatives once the assets are published, from
the channel's own numbers only — no cross-platform performance claim without a logged figure and
the median it is compared against:

```
published:   <platform: date, URL or asset id>
own numbers: <platform: metric, value, the median it is compared against>
overlap:     <commenters or repliers seen on two targets this week — count, or "not measured">
next change: <the one element or unit decision to change next time>
```

`not measured` is an allowed value. A guessed penalty or a remembered benchmark is not.

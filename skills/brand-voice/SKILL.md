---
name: brand-voice
description: >-
  Extracts a channel voice profile (voice.md) from posts the operator already published: sentence
  rhythm, paragraph shape, opening and closing moves, punctuation habits, the author's own
  vocabulary, and a banned list derived from what the samples never do. Enforces that profile on
  later drafts as mechanical checks instead of adjectives. Run when a draft "does not sound like
  us", when a channel starts or a second writer joins, or when another skill needs a voice to
  write in. Not for collecting what the audience says (that is `audience-research`) and not for
  writing the opening line (that is `hook-engine`).
license: MIT
metadata:
  version: 0.1.0
  platforms: [telegram, tiktok, youtube, threads]
  updated: 2026-12-07
---

# Brand voice

Voice is a set of measurements taken from work the operator already published: sentence lengths,
paragraph shapes, opening and closing moves, punctuation habits, repeated words, and — by what
never appears — the moves the author does not make. Extraction turns those into values and tests.
Description cannot: "friendly, direct, a little irreverent" picks out no draft from any other
draft, so no check can fail, so nothing about the next post changes. An adjective list is not a
weak voice profile; it is not a profile. No platform limit enters this skill.

## When this fires

- A draft was rejected with "this does not sound like us" and nobody can name the rule it broke.
- A channel starts, or a second writer joins and needs the voice without the whole archive.
- Another skill is about to draft and `voice.md` is missing, or its drift log is older than the
  operator's last change of format or speaker: `hook-engine`, `retention-script`,
  `telegram-channel`, `tiktok-playbook`, `youtube-playbook`, `threads-playbook` read `voice.md`
  before they write.
- A post broke a recorded rule, was approved anyway, and the channel is satisfied with it.

Not for collecting how the audience talks: that is `audience-research`, and their words are not
the author's voice. Not for choosing the opening: that is `hook-engine`. This skill decides only
whether a line sounds like the author.

## What a voice profile contains

Seven measured blocks plus a confidence field. Each block maps to at least one check in
`references/voice-checks.md` that can fail on a draft.

Seven measured blocks plus a confidence field, each mapped to a check in
`references/voice-checks.md`. Block definitions, the literal fillable file and the completeness
rule live in `references/profile-anatomy.md` — read it before running the extraction.

## Extraction procedure

Work in this order. A step is done only when its completion criterion holds.

1. **Confirm there is something to extract.** Take only text published under the channel. Exclude
   drafts, captions by someone else, reposts, and posts the operator would write differently now.
   Completion: every sample has a stable ID, format and location — or stop and report that the
   channel has no measurable voice yet. This skill does not invent one.
2. **Stop at saturation.** Add published posts until one more changes no rule. Completion: the
   last sample added produced no new rule, and the set holds every published format.
3. **Normalize without editing.** Strip platform decoration — markdown emphasis, link previews,
   signatures, "show more" artefacts — and keep punctuation, casing and spacing as published.
   Completion: re-reading a normalized sample against the original changes no word.
4. **Measure sentence rhythm.** Split on terminal punctuation, count words per sentence, record
   the shortest, median and longest, quoting the sentence behind each extreme. Set `median_band`
   to the lowest and highest per-sample median. Completion: values exist and re-measuring one
   sample by hand reproduces its median.
5. **Measure paragraph shape.** Record the shortest and longest paragraph in lines and whether
   paragraphs end closed or hang open. Completion: every sample carries one shape, or both shapes
   are recorded as format-specific.
6. **Name the opening moves.** Group each sample's first sentence by what it does, not by its
   topic, and write a test another writer can apply to an unseen sentence. Completion: exactly
   one test returns true for every sample opening, and no two return true on the same sentence.
7. **Name the closing moves.** Repeat step 6 on the last sentence: question to the comments,
   restated claim, instruction, next-time teaser, plain stop. Completion: same criterion.
8. **Census punctuation and typography.** Count every mark the samples use — em dash, en dash,
   parentheses, ellipsis, exclamation and question marks, emoji, ALL-CAPS, list marker, quotation
   glyphs, beat breaks — and record the highest count in one sample as that mark's budget.
   Completion: every mark present has a row, and rows exist only for marks present.
9. **Collect the author's own vocabulary.** List content words that repeat across samples, and
   for each the alternates a generic writer would substitute and the author never uses.
   Completion: every row cites its sample IDs; `min_vocabulary_hits` is the lowest count of
   keep-terms found in any single sample.
10. **Derive bans from absence.** Check the list a generic writer reaches for against every
    sample: greeting openers, "in this video" framing, urgency calls to action, engagement-bait
    questions, stacked emoji, exclamation chains, hashtag stuffing, AI-cluster vocabulary. A
    candidate with no occurrence becomes a row with the sample count checked and a replacement
    that is a move, not a mood.
11. **Resolve contradictions.** Where samples disagree — one uses em dashes, another has none —
    record the rule as a range or as "allowed, not required". Never guess at intent. Completion:
    no rule has a failing sample except rows listed in `## Exceptions` with the sample ID.
12. **Fill the template and write `voice.md`** into the operator's working folder, outside any
    skill directory. Completion: the checks in `references/voice-checks.md` return pass on every
    sample. A profile that fails its own samples encodes the extractor's taste, not the voice.

## Worked example

Illustration, not a real sample set. Three published openings: "We rebuilt the checkout last
spring and lost a month of revenue." / "A month of revenue, gone, because we rebuilt the
checkout." / "The checkout rebuild cost us a month of revenue."

Each puts the concrete cost in the first clause; none opens with a greeting, a question, or a
promise about what follows. One opening move, *cost first, no frame*, tested as "the first clause
names a concrete quantity or event the author paid for". The same pass yields the ban row
`opening greeting | none of the samples | start with the cost` — absence, not taste.

## Enforcement

Read `references/voice-checks.md` and run every check before approval, recording one line each:
name, pass or fail, the offending span quoted.

- A draft is releasable only when every check passes. A check that does not apply is recorded as
  not-applicable with its reason; never skipped. Clear a failure by editing the draft, not by
  widening the profile to fit it.
- The reverse case has one direction: a sample that fails a rule proves the rule overfit the rest
  of the set. Move that sample into `## Exceptions` with its ID, or restate the rule as a range,
  then re-run the checks over the whole set.
- Voice checks are not claim checks: a draft can pass every one and still be false, off-topic or
  unsafe. Voice bounds how it is written, not whether it is worth posting.

## Recalibration

Recalibrate when one of these holds, and not because a single draft failed:

- The operator starts a format with no samples, or the speaker changes: a new host, a co-author,
  a switch to the collective voice. Older posts no longer reading as current work also counts.
- A rule fires on nearly every draft, those drafts are approved, and the channel is satisfied
  with them: the rule is stale, not the drafts. The same holds when a platform's export changes
  the typography, so the census measures the platform rather than the author.

Procedure: add fresh samples until saturation, re-run only the steps touching the changed
dimension, lower `confidence` where a dimension lost its samples, keep the old profile under a
dated name, and re-run the checks over the full set. Log date and trigger in `## Drift log`.

## Failure modes

| Symptom | Cause | Fix |
|---|---|---|
| Profile reads "warm, direct, a little funny" | adjectives written instead of measured | redo the measurement steps; every rule is a value or a test |
| Every draft fails the same check | rule came from one unusual sample | move that sample to exceptions, restate the rule as a range |
| Banned list deletes the channel's catchphrase | bans came from taste, not absence | re-derive from absence; keep signature terms as keep-terms |
| Two channels produce identical profiles | both filled from the generic candidate list | re-extract per channel and compare rows against sample IDs |
| Drafts pass every check and still sound flat | enforcement used as a generator | checks bound a draft; the idea comes from the content and `hook-engine` |
| Platform boilerplate appears in the ban list | samples pasted from the rendered page | normalize in step 3 and re-derive |

## References

- `references/profile-anatomy.md` — read before the extraction: what each block holds, the literal
  fillable file, and the completeness rule.
- `references/voice-profile-template.md` — copy and fill when writing `voice.md` (step 12).
- `references/voice-checks.md` — open before reviewing any draft against the profile
  (Enforcement).

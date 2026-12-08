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

Voice is measured from work the operator already published: sentence lengths, paragraph shapes,
opening and closing moves, punctuation habits, repeated words, and — by what never appears — the
moves the author does not make. Extraction turns those into values and tests. Description cannot:
"friendly, direct, a little irreverent" picks out no draft from any other draft, so no check can
fail, so nothing changes. An adjective list is not a weak voice profile; it is not a profile.

## When this fires

- A draft was rejected with "this does not sound like us" and nobody can name the rule it broke.
- A channel starts, or a second writer joins and needs the voice without reading the archive.
- Another skill is about to draft and `voice.md` is missing or stale: `hook-engine`,
  `retention-script`, `telegram-channel`, `tiktok-playbook`, `youtube-playbook`, `threads-playbook`
  all read it before they write.
- A post broke a recorded rule, was approved anyway, and the channel is satisfied with it.

Not for collecting how the audience talks: that is `audience-research`, whose words are not the
author's. Not for choosing the opening: that is `hook-engine`. This skill decides one thing:
whether a line sounds like the author.

## What a voice profile contains

Seven measured blocks plus a confidence field, each mapped to a check below.

| Block | Holds | Decides |
|---|---|---|
| Sentence rhythm | shortest, median, longest words per sentence; `median_band` = per-sample median range | C1, C2, C3 |
| Paragraph shape | lines per paragraph, whether paragraphs close or hang | C4 |
| Opening moves | named moves, each with a written test | C5 |
| Closing moves | named moves, each with a written test | C6 |
| Punctuation and typography | every mark, its highest count per sample, the chosen glyph and list style | C7, C8 |
| Vocabulary | terms the author keeps, alternates the author avoids, the lowest hit count across samples | C9 |
| Banned patterns | patterns with no occurrence in the samples, each with a replacement | C10 |

`confidence` is decided, not felt: `thin` when a published format has no sample; `solid` when every
format is sampled and every rule cites a sample ID; `strong` when every rule also passes on every
sample and a second extractor reproduced the banned list. Copy and fill
`references/voice-profile-template.md`. Skeleton:

```markdown
---
voice_of: <handle or publication name>
sampled_on: <YYYY-MM-DD>
sample_count: <int>
formats: [<format>, <format>]
platforms: [<telegram|tiktok|youtube|threads>]
confidence: <thin|solid|strong>
supersedes: <path or none>
---

## Sample set
| ID | format | published | where it lives |
| s1 | <format> | <YYYY-MM-DD> | <URL or export ref> |

## Sentence rhythm
| value | words |
| shortest | <int> — "<the sentence>" |
| median | <int> |
| median_band | <int> to <int> |
| longest | <int> — "<the sentence>" |

## Paragraph shape
- lines per paragraph: <int> to <int>
- paragraphs end: <open|closed>

## Opening moves
| move | test that decides it | samples |
| <name> | the first clause <does what> | s1, s4 |

## Closing moves
| move | test that decides it | samples |
| <name> | the last sentence <does what> | s2, s3 |

## Punctuation and typography
| mark | highest per sample | rule |
| <mark> | <int> | <required / allowed to budget / never> |

## Vocabulary
| kind | term | samples | substitute |
| keep | <term> | s1, s3 | <alternate never used, or none> |
min_vocabulary_hits: <int>

## Banned patterns
| pattern | in samples | replacement |
| <literal or regex> | none of <int> | <the move to write instead> |

## Register
- person / tense / mode / address form: <value each>

## Exceptions
| sample | rule it breaks | why it stays |

## Drift log
| date | dimension | trigger |
```

A placeholder left is unfinished: every `<...>` holds a sampled value, or the block is deleted
with a line naming the missing samples.

## Extraction procedure

Work in this order. A step is done only when its completion criterion holds.

1. **Confirm there is something to extract.** Take only text published under the channel: no
   drafts, captions by someone else, reposts, or posts the operator would rewrite now. Completion:
   every sample has a stable ID, format and location — or stop and report that the channel has no
   measurable voice yet. This skill does not invent one.
2. **Stop at saturation.** Add published posts until one more changes no rule. Completion: the
   last sample added produced no new rule, and the set holds every published format.
3. **Normalize without editing.** Strip platform decoration — markdown emphasis, link previews,
   signatures, "show more" artefacts — keeping punctuation, casing and spacing. Completion:
   re-reading a normalized sample against the original changes no word.
4. **Measure sentence rhythm.** Split on terminal punctuation, count words per sentence, record
   shortest, median and longest, quoting the sentence behind each extreme. Set `median_band` to
   the lowest and highest per-sample median. Completion: re-measuring a sample by hand reproduces
   its median.
5. **Measure paragraph shape.** Record the shortest and longest paragraph in lines and whether
   paragraphs end closed or hang open. Completion: every sample carries one shape, or both shapes
   are recorded as format-specific.
6. **Name the opening moves.** Group each sample's first sentence by what it does, not its topic,
   and write a test another writer can apply to an unseen sentence. Completion: exactly one test
   returns true for every sample opening, and no two on the same sentence.
7. **Name the closing moves.** Repeat step 6 on the last sentence: question to the comments,
   restated claim, instruction, next-time teaser, plain stop.
8. **Census punctuation and typography.** Count every mark the samples use — em dash, en dash,
   parentheses, ellipsis, question and exclamation marks, emoji, ALL-CAPS, list marker, quotation
   glyphs, beat breaks — recording the highest count in one sample as that mark's budget.
   Completion: every mark present has a row, and rows exist only for marks present.
9. **Collect the author's own vocabulary.** List content words that repeat across samples, and
   the alternates a generic writer would substitute and the author never uses. Completion: every
   row cites its sample IDs; `min_vocabulary_hits` is the lowest keep-term count in one sample.
10. **Derive bans from absence.** Check each candidate a generic writer reaches for against every
    sample: greeting openers, "in this video" framing, urgency calls to action, engagement-bait
    questions, stacked emoji, exclamation chains, hashtag stuffing, AI-cluster vocabulary. One
    with no occurrence becomes a row: the count checked, and a replacement that is a move.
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
`greeting opener | none of the samples | start with the cost` — absence, not taste.

## Enforcement

Run `python tools/check_voice.py --profile voice.md --text-file draft.txt` before approval. It
prints one line per check; C5 and C6 stay manual (`manual: C5, C6`). Exit 2 is never a pass.

- A draft is releasable only when every check passes. A check that does not apply is recorded as
  not-applicable with its reason, never skipped. Clear a failure by editing the draft, never by
  widening the profile.
- **Enforcement is gated on `confidence`.** At `thin` every check is advisory — report failures, do
  not block; at `solid` or `strong` they block. A one-post profile that blocks its own author's
  next post is a bug in the profile, not a finding about the draft.
- A sample that fails a rule proves it overfit the set: move that sample into `## Exceptions`
  with its ID, or restate the rule as a range, then re-run over everything.
- Voice checks are not claim checks: a draft can pass every one and still be false, off-topic or
  unsafe. Voice bounds wording, not whether the post is worth publishing.

## Recalibration

Recalibrate when one of these holds, and not because a single draft failed:

- The operator starts a format with no samples, or the speaker changes: a new host, a co-author,
  a switch to the collective voice, older posts no longer reading as current work.
- A rule fires on nearly every draft, those drafts are approved, and the channel is satisfied
  with them: the rule is stale, not the drafts. Same when a platform export changes the
  typography, so the census measures the platform, not the author.

Procedure: add fresh samples until saturation, re-run the steps touching the changed dimension,
lower `confidence` where a dimension lost its samples, keep the old profile under a dated name,
re-run the checks over the full set, and log date and trigger in `## Drift log`.

## Failure modes

| Symptom | Cause | Fix |
|---|---|---|
| Profile reads "warm, direct, a little funny" | adjectives written instead of measured | redo the measurement steps; every rule is a value or a test |
| Every draft fails the same check | rule came from one unusual sample | move that sample to exceptions, restate the rule as a range |
| Banned list deletes the channel's catchphrase | bans came from taste, not absence | re-derive from absence; keep signature terms as keep-terms |
| Two channels produce identical profiles | both filled from the generic candidate list | re-extract per channel against sample IDs |
| Drafts pass every check and still sound flat | enforcement used as a generator | checks bound a draft; the idea comes from the content and `hook-engine` |
| Platform boilerplate appears in the ban list | samples pasted from the rendered page | normalize in step 3 and re-derive |

## References

- `references/voice-profile-template.md` — copy and fill when writing `voice.md` (step 12).
- `references/voice-checks.md` — the checks the tool automates, plus the C5/C6 manual rubric (Enforcement).

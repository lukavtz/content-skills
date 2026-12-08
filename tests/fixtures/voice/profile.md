---
voice_of: Fixture Channel
sampled_on: 2026-11-30
sample_count: 2
formats: [post]
platforms: [telegram]
confidence: solid
supersedes: none
---

# Voice profile — Fixture Channel

## Sample set

| ID | format | published | where it lives |
|---|---|---|---|
| s1 | post | 2026-11-03 | tests/fixtures/voice/pass-1.txt |
| s2 | post | 2026-11-10 | tests/fixtures/voice/pass-2.txt |

## Sentence rhythm

| value | words |
|---|---|
| shortest | 4 — "Then the refunds arrived." |
| median | 9 |
| median_band | 7 to 13 |
| longest | 18 — "We shipped it on a Friday and nobody noticed until Monday." |

## Paragraph shape

- lines per paragraph: 1 to 3
- paragraphs end: closed
- open-loop paragraphs appear in: none

## Opening moves

| move | test that decides it | samples |
|---|---|---|
| cost first | the first clause names a concrete quantity or event the author paid for | s1, s2 |

## Closing moves

| move | test that decides it | samples |
|---|---|---|
| plain stop | the last sentence states a result without a call to action | s2 |

## Punctuation and typography

| mark | highest per sample | rule |
|---|---|---|
| em dash | 1 | allowed to budget |
| parentheses | 1 | allowed to budget |
| ellipsis | 1 | allowed to budget |
| exclamation mark | 0 | never |
| question mark | 1 | allowed to budget |
| emoji | 0 | never |
| ALL-CAPS words | 1 | allowed to budget |
| list marker | - | allowed to budget |
| quotation glyphs | "" | allowed to budget |
| beat break | blank line | allowed to budget |

## Vocabulary

| kind | term | samples | substitute |
|---|---|---|---|
| keep | rebuild | s1, s2 | none |
| keep | cost | s1, s2 | none |
| keep | revenue | s1, s2 | none |
| avoid | actually | none of 2 | in fact |
| avoid | viral | none of 2 | popular |

min_vocabulary_hits: 2

## Banned patterns

| pattern | in samples | replacement |
|---|---|---|
| in this video | none of 2 | start with the claim |
| game changer | none of 2 | name the measured effect |
| /\b(?:smash\|hit) that (?:like\|subscribe)\b/ | none of 2 | ask once, specifically |
| follow for more | none of 2 | close on the next concrete step |

## Register

- person: first plural
- tense: past
- mode: written
- address form: neutral
- sentence openings that start with a conjunction: allowed

## Exceptions

| sample | rule it breaks | why it stays |
|---|---|---|

## Drift log

| date | dimension | trigger |
|---|---|---|

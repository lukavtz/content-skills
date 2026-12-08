---
voice_of: <handle or publication name>
sampled_on: <YYYY-MM-DD>
sample_count: <int>
formats: [<format>, <format>]
platforms: [<telegram|tiktok|youtube|threads>]
confidence: <thin|solid|strong>
supersedes: <path or none>
---

# Voice profile — <voice_of>

Copy to `voice.md` in the operator's working folder. Replace every `<...>` with a value taken from
the samples, quote the sample where a rule rests on one, and delete a block only with a line
naming the samples that were missing. A leftover placeholder means the profile is unfinished.

## Sample set

| ID | format | published | where it lives |
|---|---|---|---|
| s1 | <format> | <YYYY-MM-DD> | <URL or export ref> |
| s2 | <format> | <YYYY-MM-DD> | <URL or export ref> |

Formats without samples: <list, or none>

## Sentence rhythm

| value | words |
|---|---|
| shortest | <int> — "<the sentence>" |
| median | <int> (across the whole set) |
| median_band | <int> to <int> (lowest to highest per-sample median) |
| longest | <int> — "<the sentence>" |

Measured on: <sample IDs>

## Paragraph shape

- lines per paragraph: <int> to <int>
- paragraphs end: <open | closed>
- open-loop paragraphs appear in: <sample IDs, or none>

## Opening moves

| move | test that decides it | samples |
|---|---|---|
| <name> | the first clause <does what> | s1, s4 |

Banned opening patterns live in `## Banned patterns`, not here.

## Closing moves

| move | test that decides it | samples |
|---|---|---|
| <name> | the last sentence <does what> | s2, s3 |

## Punctuation and typography

| mark | highest per sample | rule |
|---|---|---|
| em dash | <int> | <required / allowed to budget / never> |
| parentheses | <int> | <rule> |
| ellipsis | <int> | <rule> |
| exclamation mark | <int> | <rule> |
| question mark | <int> | <rule> |
| emoji | <int> | <rule> |
| ALL-CAPS words | <int> | <rule> |
| list marker | <- / 1. / none> | <rule> |
| quotation glyphs | <"" / «» / ''> | <rule> |
| beat break | <blank line / break / none> | <rule> |

Marks absent from the samples are absent from this table. A mark with no row has budget zero.

## Vocabulary

| kind | term | samples | substitute |
|---|---|---|
| keep | <term> | s1, s3 | <the alternate never to use, or none> |
| avoid | <term> | none of <int> | <the keep-term to use instead> |

min_vocabulary_hits: <int>

## Banned patterns

| pattern | in samples | replacement |
|---|---|---|
| <literal or regex> | none of <int> | <the move to write instead> |

## Register

- person: <first singular | first plural | second>
- tense: <past | present | mixed, with the split>
- mode: <spoken | written>
- address form: <ты | вы | neutral | not marked in this language>
- sentence openings that start with a conjunction: <allowed | never, with sample IDs>

## Exceptions

| sample | rule it breaks | why it stays |
|---|---|---|
| s7 | <rule> | <published deliberately; keep the rule as a range> |

## Drift log

| date | dimension | trigger |
|---|---|---|
| <YYYY-MM-DD> | <block> | <format added / speaker changed / rule stale> |

# Voice profile anatomy

The literal profile file, block by block, plus the completeness rule. `SKILL.md` names the
blocks; this file holds the document the agent fills.

| Block | Holds | Decides |
|---|---|---|
| Sentence rhythm | shortest, median, longest words per sentence; `median_band` = per-sample median range | sentence ceiling, median band, short-sentence floor |
| Paragraph shape | lines per paragraph, whether paragraphs close or hang | paragraph ceiling |
| Opening moves | named moves, each with a written test | which first sentences are allowed |
| Closing moves | named moves, each with a written test | which last sentences are allowed |
| Punctuation and typography | every mark, its highest count per sample, the chosen glyph and list style | punctuation budget, typographic consistency |
| Vocabulary | terms the author keeps, alternates the author avoids, the lowest hit count across samples | substitution check |
| Banned patterns | patterns with no occurrence in the samples, each with a replacement | banned-pattern scan |

`confidence` is decided, not felt: `thin` when a published format has no sample or a rule cites
none; `solid` when every published format is sampled and every rule cites a sample ID; `strong`
when every rule also passes on every sample and a second extractor reproduced the banned list.

## The literal file

The template is `voice-profile-template.md`. Fill it, placeholders and all:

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
| s1 | <format> | <date> | <URL or export ref> |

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

## Closing moves
| move | test that decides it | samples |

## Punctuation and typography
| mark | highest per sample | rule |

## Vocabulary
| kind | term | samples | substitute |
min_vocabulary_hits: <int>

## Banned patterns
| pattern | in samples | replacement |

## Register
- person / tense / mode / address form: <value each>

## Exceptions
| sample | rule it breaks | why it stays |

## Drift log
| date | dimension | trigger |
```

A profile with a placeholder left is unfinished: every `<...>` holds a sampled value, or the
block is deleted with a line naming the samples that were missing.


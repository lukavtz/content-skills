# Voice checks

Ten checks to run on a draft against `voice.md`. Each one is decided by reading the draft and the
profile — no judgement of quality, tone, or "feel". Record the result per check: pass, fail with
the offending span quoted, or not-applicable with the reason. A draft is releasable only when no
check fails.

Every value comes from the profile block the check names. Nothing here is decided by reading
the draft for quality, register or "feel".

## Running the checks

`python tools/check_voice.py --profile voice.md --text-file draft.txt [--json]` reads `voice.md`,
validates it against `data/voice-profile.schema.json`, and automates C1-C4, C7, C9 and C10. Exit 0
means every implemented check passed; exit 1 names each failing check; exit 2 means the profile or
draft cannot be read or the profile does not match the schema, and is never a pass. C5 and C6
remain a manual rubric and are reported as `manual: C5, C6`.

A banned-pattern row is a regular expression when it is written `/.../`, starts with `regex:`, or
contains regex syntax such as `\b`, `(?:...)`, `[...]`, `.*` or `|`; every other row is literal.
Literal banned patterns, `avoid` terms and `keep` terms match case-insensitively. Inside a table
cell, a literal `|` is written `\|`.

## C1 — Sentence ceiling

A sentence ends at `.`, `!`, or `?`; a line break inside a paragraph does not end one. Count
words per sentence. Fail when any sentence exceeds the profile's `longest` value. Report the
sentence and its count.

## C2 — Median band

Count words in every sentence. Median of an odd count is the middle value; of an even count,
the mean of the two middle values, rounded down. Fail when the median falls outside
`median_band`. A draft whose median sits outside the band is written in a rhythm the samples do
not use, however correct each sentence is.

## C3 — Short-sentence floor

Fail when no sentence is at or below the profile's `shortest` value. The samples carry that
rhythm; a draft of only long sentences is a different voice even when its median is in band.

## C4 — Paragraph ceiling

A paragraph is the text between blank lines. Count its hard line breaks plus one. Fail when any
paragraph exceeds the profile's `lines per paragraph` upper value.

## C5 — Opening move

Take the first sentence of the draft. Apply each test in `## Opening moves` to it. Fail when no
test returns true, or when more than one returns true. Passing means the first sentence matches
exactly one recorded move.

## C6 — Closing move

Same procedure as C5 on the last sentence, against `## Closing moves`. Two mechanical
exemptions: a draft of one sentence records C6 as not-applicable with `single sentence`; a
format listed in the profile's `formats` but with no `## Closing moves` rows records
not-applicable with that format name.

## C7 — Punctuation budget

For each mark in `## Punctuation and typography`, count occurrences in the draft and fail when
the count exceeds that mark's highest-per-sample value. A mark with no row in the profile has
budget zero: one occurrence fails.

## C8 — Typographic consistency

Fail when the draft mixes glyphs the profile fixes to one form: any dash other than the profiled
dash, any quotation glyph other than the profiled one, any list marker other than the profiled
one. Fail when the draft is inconsistent with itself on any of these within one post.

## C9 — Vocabulary

For each `avoid` row, search the draft for that term; fail on any match, quoting it. For each
`keep` row, search the draft for the term; a keep-term counts once however many times it appears.
Fail when the count of distinct keep-terms present is below `min_vocabulary_hits`. A `keep` row
with a named substitute also fails the draft when the substitute appears and the keep-term does
not.

## C10 — Banned-pattern scan

Search the draft for each pattern in `## Banned patterns`, literally when the row is literal and
as a regex when the row is a regex. Fail on any match, quoting it. The replacement text is the
edit to make; if it does not fit the sentence, rewrite the sentence around it. Never delete the
row to clear the check — that is a change to `voice.md`, made only through `## Recalibration`.

## Order of work

Run C10 first: a banned match usually explains several other failures, and clearing it before
re-counting avoids two rounds of edits. C1 through C4 are counts; re-run them after any edit that
changes a sentence, because a count taken before an edit describes a draft that no longer exists.

A check is never widened to fit one draft. If a draft fails C7 or C9 in a way the operator wants
to publish, the decision is to change `voice.md` with a drift-log entry, then re-run all checks
against every sample. Editing the profile copy inside a channel skill is not a recalibration; that
copy is derived output and is overwritten on the next run.

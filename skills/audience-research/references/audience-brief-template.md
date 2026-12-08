# Audience brief template

One brief per channel per research run. Copy the block, fill every field. Angles are written
against this file, so a field that reads like a summary is a field that produced a vague angle.

## The block

```
brief:                <channel handle> / <YYYY-MM-DD>
surfaces read:        <surface> <n items>, <surface> <n items>
items harvested:      <int total>; distinct authors: <int>
commenters:           follows <n>, search <n>, competitor <n>, unknown <n>
absent:               <who never appears in any artifact + which surface would show them>

what I expected:      <the guess written before reading, verbatim>
what contradicted it: <span + ID, or NONE FOUND>

pains (ranked):
  1. <pain in the audience's own words> — <single|repeated|dominant>, <n> authors, IDs <...>
     their term:      "<term>"
     what they do now: "<the workaround, quoted or NONE OBSERVED>"
  2. <...>
  3. <...>

job:                  <what they are trying to get done, in their framing, one sentence>
objections:           <objection> — <span + ID>
questions asked:      <question> — <label>, <n> authors, IDs <...>
outcome words:        <what they call the result they want> — <span + ID>
our words they do not use:
  <operator term> -> used | unused | replaced by "<audience term>"
asks we do not serve: <request + ID, or NONE>
confidence:           <thin|supported|strong> — <the artifact count and spread it rests on>
would change it:      <the artifact or surface that would overturn the main pain>
```

## Allowed values

- `surfaces read` — named surfaces from the skill's source table, each with its count. A count is
  the number of artifacts opened, not the number shown by the interface.
- `commenters` — role tags only: `follows`, `search`, `competitor`, `unknown`. No age, gender,
  income, or location unless the person typed it about themselves; then it is recorded as a quote,
  not as a segment.
- Frequency labels — `single` (one author), `repeated` (two or more distinct authors), `dominant`
  (present in most artifacts read for that surface). Never a percent, never a ratio.
- `confidence` — `thin` when the main pain rests on singletons or one surface; `supported` when it
  has two or more distinct authors per surface and at least two surfaces agree; `strong` when a
  reply or DM restates the same pain in different words and nothing contradicts it.
- `NONE FOUND` and `NONE OBSERVED` are literal. Leaving a field blank is not a value.

## Fill-time checks

- `what I expected` was written before the first artifact was opened; its timestamp or position in
  the working note proves it.
- Every pain, objection, question and outcome word carries at least one ID.
- Every ID resolves to a stored artifact with a permalink or export reference and a date.
- Two distinct authors behind every item ranked above `single`.
- `absent` names a surface that could have shown the missing group. "Nobody" is not an answer.
- No field contains a paraphrase where the body asks for a span.
- `would change it` names something observable next week, not "more research".

## What a writer takes from it

| Writer | Field it opens | Uses it for |
|---|---|---|
| `hook-engine` | pain 1, their term, `what they do now` | mirror call-out, contradiction of the current workaround |
| `retention-script` | objections, questions asked | beats that answer the objection before it is raised |
| platform skills | outcome words, `our words they do not use` | captions and titles in the audience's vocabulary |
| `content-operator` | confidence, `would change it` | whether an angle is ready or needs one more surface |

A field no writer opens is deleted, not kept for completeness.

## When the brief is closed

A brief stays valid while the channel's format and audience hold. Re-run it when the comment mix
moves to a different question, when a new surface enters (a group, a search result set), or when
an angle built on pain 1 underperforms twice. Then write a new dated brief; keep the old one as
the audit trail of which evidence produced which angle.

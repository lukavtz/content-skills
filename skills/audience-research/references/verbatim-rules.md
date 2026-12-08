# Verbatim rules

A language bank is only worth its bytes if every line in it can be re-checked against a source.
This file states how a span is stored, how it is cut, how much identity is removed, and the check
that runs before a span reaches a draft.

## The stored record

One record per span. Seven fields, no blanks.

```
id:        a01
platform:  tiktok
artifact:  comment under our video <permalink>
date:      YYYY-MM-DD
author:    h-7f3 (stable pseudonym) | public handle, if the account is a public figure
role:      follows | search | competitor | unknown
question:  the question this span answers ("does it work for a 40-page doc")
span:      "literally what they typed"
translation: "<English rendering, or NONE>"   (only when the audience writes in another language)
```

`span` is the field that reaches a draft. Everything else exists so the span can be found again
and its weight judged. A record whose `artifact` cannot be reopened is deleted, not kept.

## Cutting

- Cut to the shortest span that still carries the meaning. A sentence beats a paragraph; a clause
  beats a sentence when the clause is the complaint.
- Mark every cut with `[...]`. Never join two non-adjacent fragments with a comma or a dash.
- Keep typos, missing punctuation, lowercase, and non-standard spellings. They are how the person
  writes, and normalizing them makes the quote look invented.
- Strip only platform decoration that the person did not type: the reply-preview block a client
  inserts, a translated "See original", a timestamp, a link preview title.
- One span per record. Two complaints in one sentence are one record if they are quoted together,
  two records if either one is used alone.
- Emoji stay if they carry the tone. An emoji rendered as `:smile:` in the export becomes the
  character in the record, or the record is not used.

## Identity

De-identification is a dial, not a switch. Turning it too far leaves text nobody could have typed.

| Setting | What it removes | What it costs |
|---|---|---|
| Public handle kept | nothing | a person's words travel attached to their name; fine for public comments on public posts |
| Stable pseudonym (`h-7f3`) | the name, not the wording | the reader cannot verify the account; the researcher still can, through the stored artifact |
| Syntactic anonymization | the name, the place, the employer, the amount | the span stops reading like real language, which is the whole asset; use only where the content identifies a private person |
| Paraphrase | everything, including the evidence | this is no longer a quote and must encode as `[INFERENCE]`, not as evidence |

A private message is not a public artifact. A DM, a closed group, or a paid chat may be read to
find the pain, but its wording does not go into a published post without the author's explicit
consent — ask them, in the thread, and keep the answer. Without consent, record the pain and mark
the span `private, not quotable`.

Default: keep the public handle for public artifacts. Use a pseudonym for a DM, a private group, or
any comment by someone who is not publicly posting to an audience. Never invent, smooth, or
reword a span to reduce identification — that produces a sentence nobody said and a brief that
looks researched. If the span cannot be quoted without identifying a private person, drop the span
and keep the pain it supports, marked as `no quotable span`.

## Translation

When the audience writes in a language other than the one the draft is in, the `span` stays in the
original and `translation` carries the rendering. The draft uses one of two forms, never a mix:

- quote the original as-is, with the translation in the body or caption, or
- quote the translation and label it as a translation in the same sentence.

A quote that is a translation must say so. A translated quote presented as the person's words is a
fabricated quote with extra steps.

## The check before a draft

A span does not enter a draft until it passes all four. Run them on the finished sentence, in the
draft, against the stored record — not on the record alone.

1. **Character check.** Compare the span in the draft with `span` in the record. Every difference
   is either a `[...]` cut you made deliberately or a defect. Typo fixes, added punctuation,
   capitalization changes, and "cleaned" grammar are defects: restore or cut.
2. **Source check.** Reopen `artifact` and compare the stored `span` with the live text. If the
   author edited or deleted it, the quote no longer exists: drop it from the draft and keep the
   record with `status: gone`. A quote checked only against your own notes is unchecked.
3. **Meaning check.** Read the span in its thread. A sentence that agrees in isolation and is
   sarcastic in context is a misquote. If the thread changes the meaning, do not use it.
4. **Attribution check.** The sentence around the quote must not widen it. "Works for me" quoted
   as "it works" makes one person a finding; the qualifier stays in or the quote is cut short and
   marked, never trimmed past the qualifying clause.

Pass all four, then the span may appear. Any fail: fix the draft, not the record.

## Two failure directions

- **Fabrication** — the span was remembered, paraphrased, translated without a marker, or
  reconstructed from the brief. Symptom: a quote that cannot be reopened. Treatment: delete from
  the draft, restore the record from the artifact.
- **Over-anonymization** — the span was cleaned into generic prose so nobody could be identified.
  Symptom: the quote reads like the brief. Treatment: store the artifact and the raw span first,
  decide identity second, and prefer the pseudonym dial to rewording.

Both produce the same downstream damage: a writer using language no viewer ever wrote, and a
hook that sounds like the operator guessed.

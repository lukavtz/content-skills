# Post anatomy

The literal shape of a Telegram channel post, and the two checks that decide whether it can travel.
Read before drafting; `SKILL.md` holds the reasoning.

## The template

```
<CLAIM — one sentence, true, no greeting. This is the list preview.>

<BODY>
<proof: the number and what it counts, or the named instance in two sentences>
<the caveat a commenter would otherwise raise, answered in one line>

<FORWARDABLE PAYLOAD — claim, proof, step, as one block a reader can paste>

<ONE ACTION — a question, a saved link, a poll answer, a join. One.>
```

No heading, no markdown title, no divider between parts if the block is under a screen. A post has
one idea; a second idea is a second post, and sending both the same day is the cadence mistake.

## First line

- The subscriber sees the post head in the chat list under the channel name. No Telegram document
  fixes where the preview cuts; the only limit key involved is the body, `post_text` =
  `platforms.telegram.limits.post_text` (4,096 characters).
- Write sentence one as if it were the whole post. If the claim needs sentence two to exist, the
  first line is a setup, not a claim.
- Delete these openers: a greeting, "В этом посте…", a restated heading, a definition, a question
  the reader did not ask, a link, a date stamp.
- No teaser that the body does not pay. The reader is already subscribed; the job is not the tap,
  it is the read and the forward.

## Forward test

Before sending, ask two questions and write the answers down:

1. **Would a reader forward this to one person? Why?** The "why" must name that person's situation,
   not the post's quality. "Because it answers the question he asked me on Tuesday" passes.
   "Because it is interesting" fails.
2. **Can the forwarded block stand alone in a chat with no channel around it?** Paste the payload
   into a blank message. If it needs the previous post, a pinned message, or the channel's voice to
   be understood, it is not the payload.

A post that fails either question is a diary entry. It may still be worth sending to the openers —
say so — but do not count it as a growth unit.

## Body checklist

| Part | Passes when | Fails when |
|---|---|---|
| Claim | one sentence a stranger can repeat | two claims joined by "и" or "and" |
| Proof | a figure with its unit, or a named instance | "многие", "исследования показывают" with no study |
| Caveat | the strongest objection answered in one line | objections left for the comments |
| Payload | pastes into a blank chat and still means something | depends on the channel's context |
| Action | exactly one, named in the last line | three asks, or a link dump |

## Language

Russian example in `SKILL.md` under "Worked example". In Russian, the same rules apply with one
extra deletion: "Привет, друзья", "Друзья", "Коллеги" as an opener, and any sentence that begins
with a colon-headed label. An English draft is rebuilt, not translated — a translated first line
keeps the source's clause order and reads as a repost.

---
name: telegram-channel
description: >-
  Writes a Telegram channel post and the decisions around it: the first line a subscriber meets,
  the body that carries the claim, the forwardable payload, one action — plus the format, cadence
  and ad-load choices that set a channel's reach and trust. Run when an asset ships to a Telegram
  channel, when posts get views but no forwards, when cadence or monetization is the question, or
  when someone is blaming a shadowban for a reach drop. Not for another platform's mechanics —
  those are `tiktok-playbook`, `youtube-playbook`, `threads-playbook` — not for the pass/fail
  limit check (`platform-specs`), and not for approving or publishing (`publishing-ops`).
license: MIT
metadata:
  version: 0.1.0
  platforms: [telegram]
  updated: 2026-12-07
---

# Telegram channel

Telegram is direct delivery, not a recommendation feed. A subscriber who stays open gets the post
in a chat list ordered by time, and Telegram documents no ranker that decides which of a channel's
posts its own subscribers see. That one fact inverts the work. There is no hook window to win and
no velocity to feed; there is a first line that has to survive a list preview, and there is a unit
that either gets forwarded or does not.

Reach inside the platform comes from mechanics the docs actually name. **Forwarding** is the first:
a forwarded copy's views are added to the original post's counter, and every post carries a share
button and a canonical `t.me` link that opens for someone without the app — docs/research/telegram.md#1-what-mechanically-drives-reach-inside-telegram.
**Recommendations** are the second: the "Similar channels" list is computed from overlap in
subscriber bases, not topic tags, and clients show it as a popup right after a join, which is the
highest-intent moment in the product — same section. Folder links convert one tap into several
joins. The December 2026 Premium news feed is a third surface with an undocumented ranker; treat
it as upside, never as the plan.

Two consequences set the whole skill. A view is not a reader: Telegram counts forwarded copies and
re-counts a returning reader after roughly four days, so the counter keeps moving for days —
docs/research/telegram.md#1-what-mechanically-drives-reach-inside-telegram. And the audience that
matters is small: in a 200-channel Russian sample (practitioner data, not a platform figure) median
post reach was 6.9–8.4% of subscribers, with only 5 of 200 above 30% —
docs/research/telegram.md#3-growth-mechanics-that-actually-work-in-2026. A channel reaching half
its list is an outlier. Every rule below is written for the people who still open the channel.

This is a channel skill, not a bot skill. Bot development is a separate product, and the upstream
`telegram-skills` corpus in `raw/` is largely about building bots; nothing here covers that beyond
the message limits that constrain a post.

## When this fires

- An asset is ready and the next surface is a Telegram channel.
- Posts collect views and no forwards: the unit that travels was never built.
- Cadence, posting hour, or ad load is being decided on a claim nobody can source.
- A reach drop is being explained as a shadowban or a first-hour failure.
- A channel is about to start selling placement and nobody has ordered the trust it spends.

Not for the opening alone — `hook-engine` writes that, this skill decides whether the opening is
the right surface at all. Not for adapting one idea across four platforms (`repurpose-matrix`), not
for another platform's mechanics (`tiktok-playbook`, `youtube-playbook`, `threads-playbook`), not
for the hard limit check (`platform-specs`), not for the human yes (`publishing-ops`).

## Inputs

| Input | Where it comes from | Missing? |
|---|---|---|
| the claim, its proof and one example | the brief, `repurpose-matrix` plan, or the operator | no claim, no post; do not build a post around a topic |
| voice profile `voice.md` with banned patterns | `brand-voice` | run it first; register is a channel property, not a per-post choice |
| the audience's own words | `audience-research` language bank | without it the first line is written in the operator's register |
| the single action the post asks for | this skill, decided before drafting | a post with no action is a diary entry |
| channel state: openers, not subscribers | `content-analytics` or channel stats | below the stats threshold, use per-post view shape and replies instead |

## What actually moves a channel

Keep the two lists apart. The left column is what Telegram documents, and it is short. The right
column is what operators report, and it is a bet with a sample size attached, not a mechanism.
Everything here is sourced in docs/research/telegram.md#1-what-mechanically-drives-reach-inside-telegram
and #3-growth-mechanics-that-actually-work-in-2026.

| Documented by Telegram | Practitioner claim, no disclosed dataset |
|---|---|
| forwarded copies add views; share button and `t.me` link on every post | a forward converts to subscribers at some unstated rate |
| similar channels from subscriber overlap, shown after a join | eligibility at ~300 subscribers, 10 slots (100 Premium) — docs/research/telegram.md#numbers-table |
| folder link joins many channels in one tap (200 chats per folder) | that folder joins hold as readers |
| Suggested Posts escrow Stars or Toncoin, pay out after 24 h, refund on deletion | that a paid repost buys retained subscribers |
| public post search is metered; hashtag search is free | that post search becomes a growth channel |
| ads: public channels with 1,000+ subscribers, 160-character copy | what a 160-character ad does to unsubscribe rate |

Three claims are traps because they sound like mechanics and the research marks all three
unevidenced — docs/research/telegram.md#6-what-is-not-evidenced:

- **Shadowban.** No Telegram document describes channel ranking, penalties or a shadowban. The
  only ranker Telegram ships is the 2026 feed, and its signals are unpublished.
- **First-hour velocity.** Views accrue for days; the counter re-counts readers after ~4 days. A
  study of 1,617 Russian channels found equal-age posts grew ×1.1 over six months while an
  age-blind comparison said ×0.60, so most "reach collapse" is the comparison, not the post —
  docs/research/telegram.md#3-growth-mechanics-that-actually-work-in-2026.
- **A universal best hour.** No study with a disclosed dataset survives. Telegram exposes a
  per-channel top-hours graph; that graph is the only defensible source.

## Formats that travel

The unit is bounded by the client, not by a ranker: one message is one notification. Pick the shape
by what the idea needs to be believed, then pay its production cost.

| Format | Right when | What it costs |
|---|---|---|
| One-idea post | the claim fits one screen and survives being forwarded alone | nothing extra; the hardest to write |
| Long post | the argument needs its evidence inline, one message still (`post_text` = 4,096) | more writing, one notification, weaker forward unit — docs/research/telegram.md#numbers-table |
| Album, 2–10 items | the proof is visual and shared context is required | captions capped at `platforms.telegram.formats.caption.limits.caption`; one notification — docs/research/telegram.md#numbers-table |
| Poll | you need a read on the audience, not a reach play | one question ≤300 chars (255 per tracker), 1–12 options; it asks, it does not say — docs/research/telegram.md#numbers-table |
| Post + linked discussion group | the value is the argument under the post | moderation load; comments are a retention surface with no documented reach effect |
| Invite-gated or paid entry | the audience already pays for depth, and the paywall is the product | every gate is a trust withdrawal; attribution only via invite links |

A poll is not a growth format and a comment thread is not a ranking signal. Both are retention and
information tools; saying otherwise is the inference the research refuses to make — same section.

## The post

Four parts, in this order. The literal template, the first-line rules and the forward test live in
`references/post-anatomy.md`; read it before drafting.

1. **First line.** The subscriber meets the post as a truncated head in the chat list, under the
   channel name and a timestamp. No Telegram document fixes where that preview cuts, so the only
   limit key that exists is the message body itself — `platforms.telegram.limits.post_text` = 4,096
   characters — and the design rule is not a character count: the first sentence must carry the
   whole claim read alone, because a list preview may show less than a sentence. No greeting, no
   restated heading, no "in this post".
2. **Body.** Pay the claim in the reader's own language: the number and what it counts, the named
   example in two sentences, the one caveat that would otherwise be raised in comments. The long
   post is allowed; a second idea is not.
3. **Forwardable payload.** The part a reader can paste into a chat without you. One block: claim,
   proof, the step. If the post only works with the channel's context around it, there is nothing
   to forward and reach stays at the openers.
4. **One action.** A reply, a poll answer, a saved link, a join. One. A post asking for three things
   gets none.

### Worked example

Same idea, two languages: the channel stopped opening with a greeting and the operator noticed
which posts they themselves skip. The events are the operator's own; a real channel substitutes its
own receipt.

**Russian, one idea, two sentences.**

> Я первым пролистываю собственные посты, если они начинаются с «Привет, друзья».
> Семь постов без приветствия — и первая пересылка от человека, которого я не знаю.

**English, the same block rebuilt, not translated.**

> I scroll past my own posts when they open with "Hey everyone."
> Seven posts without the greeting, and the first forward from someone I have never met.

Why these travel: sentence one is the claim and survives a one-line preview; sentence two is the
proof and the receipt; nothing needs the channel's earlier posts; there is no link, so the block
pastes anywhere. The action is implicit — the reader tries it on their own drafts — which is the
cheapest forward trigger there is.

## Cadence

The only quantified cadence claim in the research comes from an agency blog with no published
dataset: 1 post/day gets maximum views, a second costs ~20%, 3/day is fine under ~3K subscribers
but loses 25–30% in larger channels, 4/day loses 30–40%, 8+/day gets 2–3× fewer views per post,
news channels exempt — docs/research/telegram.md#3-growth-mechanics-that-actually-work-in-2026.
That is a **practitioner heuristic, not a measurement**. The independent 1.69M-channel study does
show per-post views collapsing as volume rises (2.68M→3.72M posts/day) but does not isolate cadence
as the cause — same section.

Design rule, stated separately from the claim above and owning no number: **one post a day is the
ceiling until the channel's own hour graph says a second post does not cannibalize the first.** Read
that graph over 4–8 weeks, compare posts at equal age, never judge a post before 48 h, and change
one variable per week. When openers are flat and volume is high, the fix is fewer, better units —
the one thing the heuristic and the large-N study agree on without either proving causation.

## The trust ladder

A channel sells attention, and it sells it in an order that costs more trust at each rung:
Telegram Ads revenue share (50%, passive) → Star reactions and paid subscriptions or paid invite
links → direct messages with a per-message fee (85% to the owner) → native sponsored posts sold
directly or through Suggested Posts → affiliate and lead-gen deals that borrow the audience's
trust — docs/research/telegram.md#4-monetization-trust-ladder.

What kills retention is documented and narrow: in a 2022 survey of Russian users, over 50% named
irrelevant content as their reason to unsubscribe, with "too many ads" and "too frequent updates"
behind it, and 68.5% mute notifications right after subscribing — docs/research/telegram.md#4-monetization-trust-ladder.
So the monetizable surface is the openers, not the subscriber count, and clickbait buys a
subscription it cannot hold.

Rules that follow, all design decisions rather than measurements:

- Every paid unit names its sender and is visibly separate from editorial. No survey supplies a safe
  ad load; the research calls a specific tolerable load an inference. Let the channel's own leave
  rate set frequency.
- Spend the ladder bottom-up. Affiliate offers aimed at the openers cost more than any ad placement.
- Prefer Toncoin over Stars for Suggested Posts: Stars can be clawed back through store refunds for
  up to 21 days — docs/research/telegram.md#4-monetization-trust-ladder.
- A vendor promising fixed subscriber counts outside Telegram's paid-invite rails is unverifiable;
  the money and the attribution both leave the platform.
- Above 10,000 subscribers in Russia, registry listing is a legal precondition for selling ads,
  per a secondary summary that must be verified — docs/research/telegram.md#5-russian-language-specifics.

## Failure modes

| Symptom | Cause | Fix |
|---|---|---|
| Views without forwards | the post is a block only the channel can use | rebuild around one self-contained claim, proof and step |
| Reach drops and someone says shadowban | no ranker is documented for channel posts | check equal-age posts and openers first; a real drop shows in the hour graph, not in a story |
| A single post looks dead at hour one | views accrue for days and readers are re-counted | wait 48 h, compare with posts of the same age |
| Every post opens with a greeting or a heading | the draft started before the claim | cut to the claim; the greeting is the writer's warm-up, not the reader's |
| Three actions per post | no single action was chosen | pick one, drop the rest, move links out of the body |
| Ad load rises, opens fall | placement outran the trust ladder | cut paid units, restore the editorial rhythm, name the sender on what remains |
| Polls appended as engagement bait | a poll was used as a reach play | use it only when the answer changes a decision |
| Post ships past 4,096 characters | `post_text` was never checked | `platform-specs`, format `post`; a long argument is two posts, not one clipped one |
| Cadence raised after a good week | a heuristic was read as a measurement | return to the ceiling rule and change one variable |

## References

- `references/post-anatomy.md` — the literal post template, the first-line rules and the forward
  test; read before drafting any post.

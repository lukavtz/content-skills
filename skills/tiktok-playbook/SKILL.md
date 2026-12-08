---
name: tiktok-playbook
description: >-
  Turns ranking mechanics into the decisions a TikTok video is shot from: a filmable shooting
  brief with second-by-second beats, the spoken line, the burned-in text and what is in frame,
  plus the calls on length, sound, caption, hashtags, text overlay and ending. Completion is the
  signal TikTok itself names as strong, so every decision here is a completion decision first.
  Run when an asset is being made natively for the For You feed, when a repurposed video keeps
  dying at the same second, or when a runtime has to be chosen rather than guessed. Not for
  ordering the body or naming its beats (that is `retention-script`, whose sheet this consumes),
  not for writing the opening line (`hook-engine`), not for checking a caption against the hard
  cap (`platform-specs`), and not for approval or scheduling (`publishing-ops`).
license: MIT
metadata:
  version: 0.1.0
  platforms: [tiktok]
  updated: 2026-12-07
---

# TikTok playbook

TikTok does not rank videos. It predicts, per viewer, the chance of a like, a share, a comment, a
follow, a finish, a skip and a "Not Interested", then orders the feed by that prediction. The
signals are named but not weighted, and the one example TikTok gives of a *strong* signal is
completion: finishing a longer video outweighs a weak one such as shared country
(docs/research/tiktok.md#1-ranking-signals, D).

That sentence governs the skill. Length, hook shape, sound, text overlay, ending and series are
not independent taste calls — each changes the share who reach the last frame, and the last frame
is where the other predicted interactions convert. Watch time is the second lever: it grows with
runtime while completion falls, so the two are traded, never maximised together
(docs/research/tiktok.md#2-video-length-vs-completion, M).

Evidence tags are the research's own and stay attached to every number: **D** = TikTok documents
it, **M** = third-party measurement over a stated sample, **P** = practitioner inference. An
untagged number is a defect. Section markers (`§4`) point into `docs/research/tiktok.md`; each
section below opens with its full anchor.

## When this fires

- An asset is being made for TikTok's feed rather than adapted from another platform.
- A runtime has to be chosen and the draft has no reason for the one it has.
- A video keeps losing viewers at a repeatable second; the diagnosis must separate length, hook
  and seam.
- A repurposed video works elsewhere and dies here — different surface, different completion math.
- The operator is about to add hashtags, a trending sound or "wait for it" copy out of habit.

Not for the body's order (`retention-script`, whose beat names are the only ones the brief uses),
the opening line (`hook-engine`), or caption-and-link distribution on Telegram (`telegram-channel`).
This skill decides what surrounds the opening and what gets filmed.

## Inputs

| Input | Where it comes from | Missing? |
|---|---|---|
| the promise the video makes | `hook-engine` output | stop; a brief without a promise has nothing to complete |
| the beat sheet, with canonical beat names and times | `retention-script` | stop; do not invent beats here — this skill consumes, never forks |
| the material: proof, receipt, demonstration, the real scene | the operator or the source | cut the beat rather than stage a fake one |
| voice profile `voice.md` | `brand-voice` | run it; spoken lines inherit its banned patterns |
| the channel's own finish rate and retention graph | TikTok analytics, read via `content-analytics` | start from the seam inventory; the next upload confirms |

## Decisions this skill makes

Seven calls, each with the option evidence supports and the cost it accepts. When two options
score close, `references/decision-table.md` has the per-option case and its falsifier.

| Decision | The options | What the evidence picks | What you give up |
|---|---|---|---|
| Length | 15–30 s · 30–60 s · 2–3 min · 10 min+ | Engagement peaks at 6.00% for 15–30 s and bottoms at 4.20% for 30–60 s, while median views invert to 11,136 at 120–180 s against 1,000 at 15–30 s (M, §2); completion is the documented strong signal (D, §1) | Short: watch time has a ceiling. Long: every added second is another exit, and the last third is watched by almost no one |
| Hook shape | terminal state · cost already paid · consensus break · mid-action · counted promise | The first three seconds are documented advice with no threshold (D, §3); mechanics are inference (P, §3) — so pick the family whose proof the material already holds | A family that needs a receipt when none exists becomes decoration; a consensus break forfeits the half of the audience that disagrees |
| Sound choice | original audio with a voice · licensed track · trending sound | Original audio is attachable by other users, so it is a distribution surface (D, §6); the feed generally avoids two videos in a row on the same sound (D, §6) | Trending sounds: entry into a crowded pool, with no evidenced reach lift (D, §6) |
| Caption and hashtags | keyword-first caption · 3–5 topical tags · #fyp | Search reads keywords in captions and subtitles and penalises "irrelevant text stacking" (D, §7); tags measured at +11% reach (9.6–13.2%), ~18% at five (M, §7) | Every tag spends caption characters from the 2,200 cap (D, §4); #fyp is never shown to do anything (P, §8) |
| Text overlay | burned-in caption track + one claim · one claim only · none | Subtitles are a documented search input (D, §7); no character cap on overlays is documented (§4) — so the constraint is legibility, not length | Overlay space that could carry the proof; text that repeats the spoken line wastes one of the two layers `hook-engine` designed |
| Loop vs hard ending | loop back to frame one · hard ending with one ask | Predicted finish and "favourite" are documented; "replay" is not a separate documented field (D, §1) — a loop targets completion, not a replay score | A loop leaves no room for a next-video pointer; a hard ending spends the rewatch |
| Series vs one-off | numbered series · standalone | Follow and profile visit are predicted interactions (D, §1); 2–5 posts/week lifts views per post up to 17%, 11+ up to 34%, with median views flat (M, §5) | A series must complete inside each episode; one bad episode carries the entry cost of the next |

## Length

Two measured numbers pull against each other, and both are correlations: 8.0M brand videos in
Jan–Jun 2026 put engagement at 6.00% for 15–30 s, 4.20% for 30–60 s and 5.90% above 180 s, while
median views run 1,000 at 15–30 s and 11,136 at 120–180 s — M,
docs/research/tiktok.md#2-video-length-vs-completion. No A/B test is published and TikTok never
says length is boosted — also §8, docs/research/tiktok.md#8-what-is-not-evidenced. The defensible
rule: **length is not penalised if retention holds, and total watch time rewards length only while
completion stays acceptable** — a trade to measure per channel, not a platform rule. Choose runtime
from debts, not from a target: sum the beat sheet's rows, and if the result lands in a bucket the
measured curve calls weak, move it to a beat boundary in a stronger one. Never pad seconds into a
beat that has no debt.

The folklore to refuse: **"seven seconds is best."** Nothing in the research supports a 7-second
optimum; the shortest measured bucket is 15–30 s and it is not the one with the most median views
(M §2). Completion benchmarks by length ("80% under 15 s") are invented tiers no study publishes
(§8). The hard caps
are ceilings, not advice: 600 s recorded in app and 3,600 s uploaded
(`platforms.tiktok.limits.video_seconds`, D, docs/research/tiktok.md#4-concrete-limits), with API
publishing at 180 s for most integrations (D §4).

The deciding number is always the channel's own finish rate, exposed in TikTok analytics (D,
docs/research/tiktok.md#1-ranking-signals). A cross-brand bucket is a prior; your graph is the
evidence.

## The shooting brief

The output is one document the operator films from without re-reading anything: a row per
`retention-script` beat, in that skill's canonical names and times, plus the layers that skill does
not own. Names and boundaries are copied unchanged — a brief that renames Debt or Landing, or
moves a boundary, has forked the structure and must be rejected.

| Column | Holds | Check |
|---|---|---|
| Beat | the `retention-script` name for the runtime: 30 s — Debt, Stake, Partial answer, Complication, Payoff, Landing; 60 s — Debt, Promise and proof stub, First proof, Re-hook, Escalation, Countercase, Payoff, Landing | exact name, no synonyms |
| Seconds | the beat's start and end, verbatim from the sheet | rows sum to the runtime, no gap |
| In frame | the one thing the eye gets at the beat's first second | differs from the row above (seam S3) |
| Spoken line | the words said, one breath, figures pronounced | not a copy of the on-screen text |
| On-screen text | short, legible at scroll speed, same gap, other angle | if the frame needs it to make sense, cut it |
| Sound | voice, track or silence for this row | one decision, not per row drift |

Fill `references/shooting-brief-template.md`: it carries the caption and cover block, a filled
30-second example and a rejection list. A filled row reads like this, not like an outline:

> `3 Partial answer | 0:08–0:14 | in frame: editor's screen, cursor on the send button | spoken:
> "so we sent it daily for eleven weeks and the replies kept falling" | on-screen: "eleven weeks,
> falling" | sound: voice, no music`

## Caption and hashtags

The caption is a search field and a completion aid, in that order. TikTok says search "values
relevance over video views and engagement", reads keywords in the video, subtitles and captions,
and that irrelevant text stacking "negatively affect[s] your video traffic" (D,
docs/research/tiktok.md#7-search--seo). So the caption states what the video is about in the words
a viewer would search, and stops.

Each size, with its tag:

- Caption ceiling 2,200 UTF-16 runes via the Content Posting API
  (`platforms.tiktok.formats.video.limits.caption`, D, docs/research/tiktok.md#4-concrete-limits).
  An in-app 4,000 is widely reported but no TikTok page states it (P §4) — build to 2,200.
- Hashtags: five in app, **scheduler-reported** since mid-2025 and confirmed only indirectly by
  Buffer's exclusion of six-plus posts (M §4, low confidence). No TikTok page states the cap; do
  not treat it as machine-enforced.
- Reach: 9.5M posts, same-account comparison, ~11% more reach with tags (9.6–13.2%), ~18% at five,
  64% of accounts gaining (M §7). A link, not a lever — the same study says so.

Three to five topical tags, each naming a thing the video is actually about; no #fyp or #foryou
(no TikTok statement that either reaches the feed, §8) and no tag stacking. Cadence and timing are
separate calls: Buffer's 11.4M-post analysis says more posting raises the ceiling and leaves the
median flat (M, docs/research/tiktok.md#5-cadence-and-timing), and **no best hour is supported** —
the two largest 2026 studies contradict each other on days and times (M §5) and TikTok documents
none (§5). Schedule from the account's own "most active times" panel, and never state a posting
hour as a platform rule.

## Sound

Sound is a licensing and distribution decision, not a reach dial. All below is D,
docs/research/tiktok.md#6-sound-and-music.

- **Original audio is the asset.** It is what other users can attach to their posts, which makes a
  sound a surface other people can distribute you through; sounds are documented as both a video
  signal and a search object (D §6).
- **The feed avoids repetition.** A similarity check means the feed "generally won't show two
  videos in a row made with the same sound", and over-used sounds are swapped for variety (D §6).
  A trending sound buys entry into a crowded pool (D §6).
- **"Trending sounds get more reach" is not evidenced.** No TikTok page quantifies a lift, and the
  common "47% more reach" figure traces to no study (D §6). Treat any such number as unsourced.
- **Business accounts are constrained.** The editor shows only the Commercial Music Library —
  600,000+ pre-cleared tracks — and general-library music in brand content "risks copyright
  infringement" (D §6). Kantar's finding that audio lifted purchase intent and brand favour is ad
  research, not organic (D §6).
- **Check the silence.** The spoken line must carry the gap when sound is off; that is why the
  on-screen text gets a second angle rather than a transcript (`hook-engine`).

The call: voice-first original audio when the spoken line carries the promise; a licensed track
when there is no speech and the picture carries it; a trending sound only when the video answers
that sound's own format, never as a reach purchase.

## Loop close

A loop is an ending, not a trick. It earns a rewatch when the last frame re-reads frame one, so the
restart is the natural next action rather than a decision. The mechanism is inference (P): finish
and favourite are predicted interactions, "replay" is not a separate field (D,
docs/research/tiktok.md#1-ranking-signals) — so a loop targets completion and whatever rewatch
follows, not a replay score.

How to build one:

- The last spoken line completes the first line's premise; it is not an echo and does not restate
  the promise.
- The last frame is frame one plus one visible difference — the proof arrived, the object moved —
  so a viewer who restarts sees the same frame load with new meaning.
- Cut on the word. No outro card, no logo, no second ask; the loop is the ask.
- **No fake "wait for it".** Withholding the answer to force a replay opens a debt the video never
  pays, and the viewer who notices leaves instead of rewinding — seam S2 in `retention-script`,
  not a loop.

Run the delete test: if removing the first half-second leaves the last frame meaningless, the pair
is one sentence and the loop is real; if the rewatch needs the viewer to remember a joke, that is a
callback, and a hard ending with one ask is the honest choice.

## Failure modes

| Symptom | Cause | Fix |
|---|---|---|
| Strong open, cliff at 60% of the runtime | the runtime was chosen before the debts were counted | re-derive from the beat sheet; move the cutoff to a beat boundary in a stronger bucket |
| Finish rate high, views flat | the idea completes but promises nothing a stranger wants | the promise is `hook-engine`'s problem; do not pad the length to compensate |
| Views rise, engagement per view falls | length bought watch time and lost completion | check finish rate before extending again; the curve is a trade, not a direction |
| Video works with sound, dies muted | on-screen text transcribed the spoken line | give it a second angle on the same gap |
| Tags added, reach unchanged | tags at five are a link, not a lever; content or completion decides | keep 3–5 topical tags; stop counting them as strategy |
| Loop feels like bait | the last frame withheld the answer instead of re-reading frame one | pay the promise, then change one visible thing between first and last frame |
| Published at "the best time" and nothing happened | the two large studies contradict each other; TikTok documents none | schedule from the account's own active-times panel and stop asserting an hour |
| Brief renames or re-times a beat | this skill forked `retention-script`'s structure | copy the names and boundaries verbatim; if the structure is wrong, fix it there |

## References

- `references/decision-table.md` — the seven decisions expanded: every option, the evidence for and
  against with tags, the call, and what would reverse it. Read when a call is contested or the
  evidence is thin.
- `references/shooting-brief-template.md` — the literal filmable template, a filled 30-second
  example and the rejection list. Copy it for every video.

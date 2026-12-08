---
name: hook-engine
description: >-
  Writes the opening that earns the next second, the tap, or the read: a video's opening
  seconds (spoken line, on-screen text, opening frame), a caption's first line, a YouTube title
  and thumbnail pair, a Threads first post, a Telegram first sentence. The hook is extracted from
  the material's own strongest element, never bolted on, and the body must pay exactly what the
  hook promises. Run when an opening is flat, when an asset dies in its first frame or first
  line, when a title and a thumbnail repeat each other, or when a sibling needs the promise
  before it can order a body. Not for ordering the body (that is `retention-script`), not for
  choosing the angle (that is `content-operator`), and not for enforcing the channel voice (that
  is `brand-voice`).
license: MIT
metadata:
  version: 0.1.0
  platforms: [tiktok, youtube, telegram, threads]
  updated: 2026-12-07
---

# Hook engine

A hook is a gap the viewer must close. Curiosity, stakes, a contradicted belief, a wrong number:
each leaves the viewer in a state they cannot sit in, and the only exit is the next beat. The
second thing a hook is: a promise the body must pay. Those two facts pull in opposite directions.
A wider gap earns more taps; a promise paid badly loses the viewer, and the platform records the
loss as a signal about the account. So the ceiling of a hook is not how far it can reach. It is
how far the body can actually follow.

The order matters. A hook is never invented first and fitted later. It is the strongest element
of the material, compressed until it fits the space the channel actually shows. When the material
holds no strong element, the fix is the material, not the wording: no opening rescues an asset
that has nothing to withhold.

## When this fires

- An asset is drafted and the opening is a greeting, a logo, a restated heading, or a warm-up.
- A video loses viewers at its open, or a post's first line earns no expansion.
- A title and a thumbnail say the same thing, so the pair adds up to one of them.
- An idea is strong in the middle and the operator cannot name the element to open on.
- A sibling is blocked: `retention-script` needs the promise before it can place the payoff, and
  `repurpose-matrix` needs the promise before it can decide which layer each platform keeps.

Not for the body: that is `retention-script`, whose beat sheet names where the promise is paid.
Not for the angle: that is `content-operator` choosing among candidates. Not for voice: a hook in
the wrong register still fails, and `brand-voice` decides register.

## Inputs

| Input | Where it comes from | Missing? |
|---|---|---|
| the chosen angle and its evidence | `content-operator` stage 2 | pick the angle first; a hook with no angle is a template |
| the material: proof, figures, scenes, the audience's own words | the operator, the source, the language bank in `audience-research` | thin material means a weak hook; say so instead of decorating |
| voice profile `voice.md` | `brand-voice` | run it first; opening moves and banned patterns apply here |
| channel and format | the brief | a different answer per channel, no default |
| the paid beat in the body | `retention-script` output, or a one-line contract written here | name the beat now; a promise with no beat is bait |

## Hook anatomy by channel

Each channel shows the viewer a different slice of the asset and imposes a different hard cut.
Design inside the cut, never at the asset's length. Every value below comes from
data/platform-specs.json, shown with its key so a stale figure is visible against the file; key
table in `references/platform-cutoffs.md`.

| Channel | What the viewer actually sees | Hard cut that governs the design | When the decision lands |
|---|---|---|---|
| Video, opening seconds | one frame, sound possibly off, text burned into the picture | no text truncation; the frame competes with everything else in view | inside the first seconds the platform's own guidance names — docs/research/tiktok.md#3-the-hook-window |
| Caption, first line | the first line above the fold, the rest behind an expansion control | `caption`: `platforms.tiktok.formats.video.limits.caption` = 2,200 characters | on the first line, before the expansion tap |
| YouTube title + thumbnail | title and image side by side in a feed of non-subscribers | `title`: `platforms.youtube.formats.short.limits.title` = 100 characters, same for long form | before the click, where a high click rate with low average view duration is what YouTube calls clickbait — docs/research/youtube.md#4-retention-mechanics |
| Telegram, first sentence | the head of a post inside a channel the subscriber already follows | `post_text`: `platforms.telegram.limits.post_text` = 4,096 characters, no collapse point | while reading the first line; the view counter keeps accruing for days, so the opening is re-read — docs/research/telegram.md#3-growth-mechanics-that-actually-work-in-2026 |
| Threads, first post | the post text as the feed presents it, among replies | `post_text`: `platforms.threads.formats.post.limits.post_text` = 500 characters | on the first sentence; replies carry a large share of views, so the opener invites one — docs/research/threads.md#1-how-distribution-works-as-documented |

The video answer and the text answer are not the same job. On video the viewer sees the promise
before reading a word; on text the first line is the only surface. Write both, then check each
against its own row. The mechanism is the same everywhere and its evidence is uneven: a gap, a
broken pattern and self-relevance are the defensible levers, an unfinished task is a return prompt
rather than a memory device, and over-promising degrades click quality measurably — all four
stated with sources in docs/research/growth-loops.md#2-hook-mechanics.

### Worked examples, one per channel

One idea throughout: a creator audits their own posting archive and finds that most underperformers
opened the same way. The figures inside these examples are that creator's own measurements, not
platform constants.

**Video, opening seconds.** Family F1, terminal state.
- Visual: the audit sheet on screen, failing rows already visible and in motion in frame one.
- Spoken: "fourteen months of posts .. the ones that died all opened the same way."
- On-screen text: "my openings were the leak".
- Paid beat: the body shows the openings that failed, then the one that held.

**Caption, first line.** Family F4, precise anomaly.
- First line: "one hundred and four of my posts opened with a greeting."
- Body: what those posts had in common, then the replacement line.
- The caption limit is the ceiling, never the target; the first sentence ends where the gap
  lands.

**YouTube title + thumbnail.** Family F5, mirror sentence, split across two surfaces.
- Title: "your first line is why nobody reads the second".
- Thumbnail text: the number from the audit, not the claim in the title.
- The pair must not repeat: the title names the belief, the thumbnail carries the evidence.

**Telegram, first sentence.** Family F2, cost already paid.
- First sentence: "I deleted a year of drafts this week, and the channel got better."
- The rest of the post prices that claim: what went, what replaced it.
- A subscriber already chose the channel, so the sentence competes with their habit, not a feed.

**Threads, first post.** Family F3, consensus break.
- First post: "posting more is not a growth strategy, it is a way to hide a weak opening."
- Replies: the openings that were hiding, one per reply.
- The post limit is generous; the first sentence still decides the tap.

## Formula families

Seven families. Each is a mechanism with a shape; the wording must come from the material. A
family whose proof the material cannot hold is not a candidate, whatever it scores on curiosity.

| Family | Mechanism | Goal it serves | Right when |
|---|---|---|---|
| F1 Terminal state | show the end, withhold the route | completion | the result is visible in one frame |
| F2 Cost already paid | lead with a real loss | completion, saves | a documented failure and its repair exist |
| F3 Consensus break | contradict a belief the audience holds | comments, follows | the channel holds a defensible position |
| F4 Precise anomaly | one odd, checkable figure | saves | a measured figure exists in the material |
| F5 Mirror sentence | describe one narrow behaviour exactly | shares | the language bank holds a verbatim behaviour |
| F6 Cut mid-action | enter a real scene at its peak | completion | a real scene has a visible turn |
| F7 Counted promise | a stated count as a visible ledger | saves, completion | the material holds that many parallel items |

One worked example per family, all layers. For video: opening visual, spoken line, on-screen text.
For text: first line, then the body line that pays it. Copy-paste blocks live in
`references/formula-cards.md` — read when filling a card or when two families score equally.

- **F1.** Visual: the finished board, tight, in motion. Spoken: "this is the whole system .. it
  took two tries." On-screen: "one board, no apps." Text: "the setup that replaced six apps."
- **F2.** Visual: the invoice, face down, then turned. Spoken: "this cost me eleven days."
  On-screen: "eleven days." Text: "eleven days, then the fix that worked."
- **F3.** Visual: the routine performed exactly as the audience performs it. Spoken: "posting
  daily is what is keeping you small." On-screen: "daily is the problem." Text: "why daily
  posting caps an account."
- **F4.** Visual: the dashboard with the real axis visible. Spoken: "one hundred and four."
  On-screen: "104 of 130." Text: "104 of 130 posts opened the same way."
- **F5.** Visual: the behaviour in its exact setting. Spoken: "you rewrite the first line for
  twenty minutes and post the rest unread." On-screen: "twenty minutes on line one." Text: "the
  first line gets the effort, the rest gets nothing."
- **F6.** Visual: the screen mid-scroll, cursor over delete. Spoken: "so the archive is open and
  i am about to delete a year." On-screen: "deleting a year." Text: "the afternoon i deleted the
  archive."
- **F7.** Visual: the counter in frame from the opening moment. Spoken: "five openings that
  failed .. the fourth one is the one i still use." On-screen: "5 openings, 1 survivor." Text:
  "five openings, one that held."

The figures in these examples are the operator's own measurements, placeholders for the real ones
the extraction procedure has to supply. A hook that carries a figure the material does not hold is
a promise with no proof behind it.

## Extraction procedure

Do not brainstorm a hook. Interrogate the material until it names one.

1. **What is the most surprising true thing here?** Write it as a sentence with no adjectives.
   If nothing in the material surprises the operator, stop: the material is the problem.
2. **What did it cost, and is the cost documented?** An amount, a duration, a named loss. No
   receipt, no cost hook.
3. **What does the audience already believe that this contradicts?** Quote the belief from the
   language bank. A contradiction nobody holds is not a contradiction.
4. **Which single figure would a stranger repeat to a friend?** Prefer the odd measured figure
   over the round one, and only if it is measured.
5. **Which beat in the body pays that sentence off, and does it arrive soon enough?** Name the
   beat by its line. No named beat, no hook.

Answer all five in writing. The strongest answer, compressed to the channel's cut, is the hook.
Two strong answers is one asset split in two, not one hook with a backup.

## The muted-first rule

On video, sound is not always on; the first frame always is. The spoken line and the on-screen
text are therefore different jobs and must differ in wording:

- The **spoken line** carries the gap in the channel's spoken register: one breath, a person
  talking, figures pronounced rather than flashed.
- The **on-screen text** carries the same gap for a viewer with no sound: short, legible at scroll
  speed, no sentence a reader must parse.
- The **first frame** carries the evidence: the result, the loss, the interrupt. If the frame
  needs the text to make sense, the frame is decoration.

Say the same words in all three layers and the second and third are wasted. Two angles on one
promise widens the set of viewers the opening catches.

## Failure modes

| Symptom | Cause | Fix |
|---|---|---|
| Strong tap, then a cliff | the promise exceeded the body | rewrite the hook down to what a named beat pays; never pad the body to reach it |
| The opening sounds like a template | a family was filled without material | run the extraction questions; if none answers, change the asset |
| The hook is accurate and nobody stops | the gap was closed inside the hook | cut the answer out of the opening and leave it to the paid beat |
| Video works with sound, dies muted | spoken line and on-screen text were copies | give the text a second angle on the same promise |
| Title and thumbnail feel like one element | the pair repeats the same claim | split surfaces: one names the belief, the other carries the evidence |
| The first line is a greeting or a restated heading | the draft started before the hook was chosen | delete the warm-up words and open on the strongest element |
| Comments ask "so what was it" | the loop was never closed in the body | the body pays it, or the hook goes |
| Every hook is a contrarian claim | one family used for every asset | write the same idea in three families and pick by the goal |
| Figures in the hook get challenged | an unmeasured figure was rounded for effect | use the measured figure or no figure |

## References

- `references/formula-cards.md` — copy-paste blocks for all seven families; read when filling a
  card or when two families score equally.
- `references/platform-cutoffs.md` — the visible prefix and the limit key for each channel; read
  before sizing a line or checking a title and thumbnail pair.

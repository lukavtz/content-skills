---
name: repurpose-matrix
description: >-
  Turn one idea into a per-platform adaptation plan for Telegram, TikTok, YouTube and Threads by
  mapping each element of the idea — claim, evidence, example, story, punchline — onto the unit
  that platform's audience actually reads, watches or replies to, and recording what stays, what
  is rebuilt and what is dropped. Use when one idea must ship to more than one platform, when a
  published piece has to travel, when a weekly fan-out is planned, or when drafts across platforms
  look like one file with different captions. Not for writing the opening: each output gets its
  own hook from `hook-engine`, and a translated hook is the first cross-post tell. Not for one
  platform's mechanics, limits or packaging — that is the platform skill and `platform-specs`.
license: MIT
metadata:
  version: 0.1.0
  platforms: [telegram, tiktok, youtube, threads]
  updated: 2026-12-07
---

# Repurpose matrix

Repurposing fails when the container is copied instead of the idea. A container is the shape a
feed presents: a channel message, a vertical video, a title-and-thumbnail package, a text post
with a reply box. Each one decides what the audience meets before they meet the idea, and each one
reads a different unit of attention — a scroll-stopping frame, a first line, a search answer, a
reply-worthy statement. Paste the container and the idea arrives in the wrong unit: every word is
present and none of them are doing the job the surface rewards.

This skill converts one idea into a per-platform adaptation plan. It keeps the claim, the
evidence, the example, the story and the punchline; it rebuilds the unit each platform reads; it
drops what the new unit cannot carry. It writes no finished asset — the platform skill does that —
and it writes no opening: each output gets its own hook from `hook-engine`, because a translated
hook is the tell that gives a port away.

## When this fires

- One idea is scheduled to ship to more than one platform.
- A published piece has to travel to the other three.
- A weekly fan-out is planned and no one has said what changes between targets.
- Drafts across platforms look like one file with different captions.
- An asset reads well in one place and dies in another, and the cause has to be named.

Not for depth in one platform's mechanics, packaging or limits — that is the platform skill and
`platform-specs`. Not for the opening line of any output — that is `hook-engine`. Not for deciding
whether the idea is worth making at all. An asset that is native by construction — a reply, an
in-joke, a trend ride built on someone else's sound — stays where it was made; forcing it across
is the failure this skill exists to prevent, not a special case of it.

## Inputs

| Input | Where it comes from | Missing? |
|---|---|---|
| the idea, with its elements | the operator, a published asset, or the research brief | extract the element inventory first; no inventory, no matrix |
| voice profile | `brand-voice` output | register rules missing — run `brand-voice` before rebuilding |
| one hook per output | `hook-engine` | absent hooks become translated hooks, which is the tell |
| target platforms | the brief or the `content-operator` week plan | choose targets from the elements, not from habit |

## The matrix

Read `references/platform-native-units.md` before filling a cell: it names the unit each platform
reads, what the audience expects in the first glance, and what a ported asset looks like there.
One row per element × platform. A row with no sentence is an output that was never adapted.

| Element | Platform | What it becomes | What it must not become |
|---|---|---|---|
| Claim | Telegram | One flat declarative sentence, proof on the line under it, so the block can be forwarded alone. | A numbered thread of hedged points that needs the whole channel to make sense. |
| Claim | TikTok | Spoken flat in the first frame with the stake visible behind the speaker. | The claim read out after a context sentence that explains why we are here. |
| Claim | YouTube | The title states the position in the words someone would type to look for it; the thumbnail shows the stake. | A curiosity-gap title whose answer arrives late and disappoints the search. |
| Claim | Threads | One sentence with no preamble, written so a reader can quote-reply to disagree. | A listicle opener that saves the point for the final line. |
| Evidence | Telegram | The number plus what it counts, inline, with a source name a reader can check. | A citation line that depends on a link preview to mean anything. |
| Evidence | TikTok | The artifact on screen — the export, the receipt, the page — while one spoken line says what it counts. | A number recited to camera with nothing behind it. |
| Evidence | YouTube | Shown on screen and named in the description with where it came from. | A stat card with no artifact, no source and no way to check it. |
| Evidence | Threads | One number and its unit in the post; the working out lives in the replies. | A table pasted as text, or five numbers in one paragraph. |
| Example | Telegram | A named instance in two sentences, readable without the rest of the post. | A story that needs the previous message to land. |
| Example | TikTok | A cold-open reenactment of the moment, acted in frame one. | "For example, in my last project" plus the backstory of that project. |
| Example | YouTube | A case section whose subject is named in the section title. | An anonymous "a client once" that proves nothing the viewer can see. |
| Example | Threads | A specific scene in plain sentences, ending on the detail that makes the general point. | A moral wrapped around a vague anecdote. |
| Story | Telegram | The turn, then the lesson, in one block; chronology compressed to the beat that matters. | A diary entry that assumes the reader was there. |
| Story | TikTok | The peak first, then the shortest route back to how it started. | Chronological setup before anything interesting happens. |
| Story | YouTube | The spine of a longer piece, one chapter per turn, with the payoff the title promised. | A short anecdote spread thin to fill a runtime. |
| Story | Threads | The turn in short paragraphs, each able to stand alone in the feed. | One unbroken block with the point in its last line. |
| Punchline | Telegram | The closing line of the block, doing the work of a share trigger. | The opening line, spent before the reader has a reason to care. |
| Punchline | TikTok | The loop-close, landing where a rewatch starts the video again. | The hook. A punchline used as a hook promises a joke, not a payoff. |
| Punchline | YouTube | The payoff the title promised, placed where the video has already earned it. | The opening line, before the promise has been made. |
| Punchline | Threads | Its own post, one line, with the setup left out. | The last line of a paragraph most readers never reach. |

Elements are extracted from the source or from the operator's own material, never invented. A
missing evidence element demotes the claim to a stated opinion and says so; it is not filled with a
plausible number. A missing example is dropped, not replaced by a generic one.

## Adaptation procedure

Fill `references/adaptation-worksheet.md` as you go. That worksheet is the artifact stage 4 of
`content-operator` reads.

1. **Inventory the elements** — mark each of the five present, absent, or held by the source but
   unusable. Complete when every row carries a source span or the literal `NONE`.
2. **Choose targets by element fit** — name, per target, the element it can carry that the other
   targets cannot (TikTok can act the example; YouTube can show the evidence at length; Threads
   can argue the claim; Telegram can hold the finished argument in one block). Complete when the
   target list follows from the elements rather than from a platform count.
3. **Assign the native unit** — one unit per target, named from `references/platform-native-units.md`.
   Complete when no target is described as "a shorter version of" another.
4. **Rebuild, do not translate** — per output, list what stays, what is rebuilt, what is dropped.
   Complete when every output has at least one rebuilt element and at least one dropped element.
5. **Commission one hook per output** — hand each target's strongest element to `hook-engine` and
   take back a hook written for that unit. Complete when no two outputs share a hook sentence and
   each hook names the element it came from. The claim may repeat; the sentence may not.
6. **Run the stand-alone test** — a reader who follows you on one platform only must get the whole
   asset with no reference to another platform. Complete when no output contains "as I said",
   "watch the video", "see the post below", or a link that exists to close a gap.
7. **Strip the cross-post tell** — check every output against the next section. Complete when each
   tell is either absent or a one-line record of how it was removed.
8. **Hand off** — give the platform skill the plan, the element inventory and that output's hook
   block. Complete when no asset text is carried from one target's draft into another's.

## The cross-post tell

| Tell | What it looks like | Remove by |
|---|---|---|
| Foreign watermark | Another editor's or app's mark burned into a corner or animating over the first frames. | Re-export from the project file. No project file: re-render or re-shoot without the overlay; cropping the corner is a second tell. |
| Wrong frame shape | Bars, blurred fill, or a landscape clip standing in a vertical slot. | Recrop on the subject for each target. Never pad, never letterbox. |
| Caption read aloud | The written caption, punctuation audible, delivered as the opening line. | Write a spoken opening with `hook-engine`; keep the caption doing caption work. |
| Text sized for another screen | On-screen text that fits a desktop mock and cannot be read on a phone. | Rebuild the text at the target's reading distance and inside its safe area. |
| Another platform's mechanics | "Link in bio", "subscribe and hit the bell", "join the channel", "1/" numbering, hashtag walls. | Replace with the target's native ask, or with nothing. |
| Medium assumptions | "Watch the part where", "see the chart above", "swipe up", "it is in the description" inside a text post. | Rewrite the sentence to reference what this audience has in front of it. |
| Shared opening sentence | Two outputs start with the same line and diverge afterwards. | One hook per output; the claim repeats, the sentence does not. |
| Stacked asks | Several calls to action imported along with the text. | One ask, native to the target, or none. |

Removal is not cosmetic: each tell is evidence that an element was carried rather than rebuilt.
The pass condition is the stranger test — a reader who follows you on one platform only must not be
able to name where the asset came from. If they can, a tell survived.

## What is not proven

That any of the four platforms down-ranks duplicated text or a recycled video is unproven in this
pack's evidence base. Do not cite a penalty you cannot source, and do not use one to justify this
skill. The reliable cost is the reader who follows you in two places and meets the same asset
twice: they learn that following you twice buys nothing. Treat audience overlap as an editorial
problem — vary the angle and the element, not only the container — and measure it in your own
numbers, not in a platform myth.

## Ordering

Cost orders the work, not reach: produce first the target whose asset costs the most to make.
That asset is the only honest test of whether the idea survives a container that gives no room to
hedge. Cheap formats flatter a weak idea — a text post can carry an unsupported claim on the
writer's credibility, a channel block can hide a missing example behind a good closing line. Spend
that cover last, after the strict container has already said yes.

- Measure the cost once per format from your own production log: hours from idea to approved
  asset, shooting and editing and asset clearance included. Order from that measurement, not from
  a reputation about which platform is expensive; the order differs per operator and per format.
- The rule inverts in one case: when one target's asset already exists and is the source of truth,
  it is the source. Build the rest from it, then apply the rule to what remains.
- Do not publish in the order you produced. Production order answers "is the idea strong";
  publication order answers overlap and schedule, and belongs to `content-operator`.
- If the most expensive output fails the stand-alone test, stop. Do not spend the cheap formats on
  an idea that already failed the strict container.

## Worked example

Input: a claim the operator has held for a year, an export from their own channel that compares two
weeks, one example week, one story about the week the schedule slipped, and a closing line — "the
schedule is the product."

Element inventory: claim present; evidence present (the operator's own export); example present
(the example week); story present (the slip); punchline present (the closing line).

Targets, ordered by the operator's measured cost — only YouTube needed a shoot:

- **YouTube** — title states the claim in the words a searcher would type; the export is shown on
  screen and named in the description; the story becomes the middle section; the punchline closes
  the video. Rebuilt: opening, evidence display. Dropped: the example week, which the section
  carries better as a screen.
- **Telegram** — one block: claim line, the export's number and what it counts, the example in two
  sentences. Evidence rebuilt as an inline figure with its source; the story dropped.
- **TikTok** — hook is the story's worst moment, spoken, with the calendar visible; the export is
  on screen while one line says what it counts; the punchline returns as the loop-close. Example
  dropped.
- **Threads** — the claim as one line; one number and its unit; the working out offered in the
  replies. Evidence display and example both dropped.

Hooks: four different sentences, each naming the element it came from. The claim repeats in all
four; the sentence never does. A reader who sees only the Threads post can still state the claim,
the number and what it counts.

## Failure modes

| Symptom | Cause | Fix |
|---|---|---|
| Two outputs open with the same sentence | Hook translated instead of commissioned | Return to step 5; hand each element to `hook-engine` separately. |
| An asset only makes sense after the other | Element copied, not rebuilt | Run the stand-alone test; rewrite from the inventory, not from the other asset. |
| Plan lists four platforms but no drops | Nothing was adapted, only resized | Name one dropped element per output or cut the target. |
| Text post reads like a script | Speech scaffolding carried onto the page | Cut spoken signposts; leave the claim and the proof. |
| Video explains something not on screen | Medium assumption survived the strip | Rebuild the evidence as something shown, or drop the evidence. |
| A target is "the short version" | Unit never assigned | Return to step 3 and name the unit from `references/platform-native-units.md`. |

## References

- `references/platform-native-units.md` — read when assigning a target's native unit or judging
  whether an asset looks ported.
- `references/adaptation-worksheet.md` — read when recording the plan; it is the stage 4 artifact.

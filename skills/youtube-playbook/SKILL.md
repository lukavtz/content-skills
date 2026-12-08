---
name: youtube-playbook
description: >-
  Produces the YouTube asset around the video: the long-form title/thumbnail pair, description,
  chapters and pinned comment, or a Short built for the swipe feed. Run when an idea or a finished
  cut has to ship to YouTube, when a long-form video gets clicks but loses viewers, when the
  question is whether an idea is a Short or a long-form, or when a title has to be found in search.
  Not for the beat order inside the video (that is `retention-script`), not for the opening line
  (that is `hook-engine`), and not for the TikTok feed rules (that is `tiktok-playbook`).
license: MIT
metadata:
  version: 0.1.0
  platforms: [youtube]
  updated: 2026-12-07
---

# YouTube playbook

YouTube runs two machines, and they are not one machine with two lengths. Long-form is a **click
then a hold**: the viewer sees a card among cards, decides to click, then decides how long to stay.
Shorts is a **swipe contest**: the video starts by itself, the only decision is whether to stay past
the first seconds, and the alternative is the next Short already loaded under the thumb. The split
is in the numbers YouTube reports — the long-form card carries impressions and click-through rate,
the Shorts card carries views, likes and subscribers with no impressions or CTR, and reports
engagement as the share who stayed past the initial seconds
(docs/research/youtube.md#1-how-youtube-says-recommendations-work). One machine is gated by a click,
the other by not swiping. Nothing below is written for both.

## When this fires

- An idea, script or finished cut has to ship to YouTube and nothing is packaged yet.
- Impressions arrive and clicks do not, or clicks arrive and the graph cliffs.
- The question is whether an idea is a Short or a long-form.
- A title has to be found in search, not just written.

Not for the beat order inside the video (`retention-script`), the opening line (`hook-engine`), or
the TikTok feed (`tiktok-playbook`).

## The two machines

| | Long-form | Shorts |
|---|---|---|
| How the viewer arrives | an impression in Home, search or suggested; the click is a decision | autoplay; a view counts when the Short starts or replays, no minimum watch time |
| What they decide | click, then stay | stay past the initial seconds, then replay |
| What proves it worked | impressions → CTR, then average view duration and average % viewed | "Stayed to watch", engaged views (loops excluded), average view duration among those who stayed |
| Metric card | views, average view duration, impressions, CTR | views, likes, subscribers — no impressions, no CTR |
| What to optimize | the pair, never CTR alone: high CTR with low average view duration is what YouTube names as clickbait | the first frame and the loop; public views are inflated by autoplay and replays |
| Failure it invites | the promise outruns the video | the first frame is a title, not a picture |
| Format cap | `platforms.youtube.formats.long.limits.video_seconds` = 900 s before verification | `platforms.youtube.formats.short.limits.video_seconds` = 180 s, square or vertical |

On long-form you buy a click; on Shorts there is no click to buy, so CTR is neither available nor
worth chasing. There is also no CTR number to clear: YouTube publishes a distribution instead — half
of all channels and videos fall between 2% and 10%, wider for videos under a week old or under 100
views, with a warning against reacting to small movements or testing several thumbnails on one video
(docs/research/youtube.md#7-what-is-not-evidenced). Read the pair against your own baseline and the
average view duration beside it. See docs/research/youtube.md#2-shorts-mechanics for the view and
engaged-view split.

## Packaging (long-form)

Title and thumbnail are one sentence in two halves, read in the same glance. Put the concrete object
in the image and the claim in the words, and never let the halves say the same thing: a thumbnail
that repeats the title wastes half the card, and halves that disagree read as two videos.

- **The gap must survive a two-word glance.** The card is processed as an image first. If the two
  words left in the head are the *topic* ("newsletter", "workflow"), there is no question and no
  reason to click; if they are the *turn* ("replies fell", "it cost"), the card has a gap. Design
  rule, not a platform measurement.
- **The title cap is a search ceiling, not a target.** `platforms.youtube.formats.short.limits.title`
  is 100 characters and the same cap applies to a long-form title; the load belongs in the first few
  words, because the tail may never be read. Do not pad to 100 and do not truncate the claim.
- **The thumbnail.** No entry in `data/platform-specs.json` covers images — one integer per limit
  cannot hold two dimensions. Dimensions, aspect and size are in docs/research/youtube.md#3-packaging:
  3840×2160 long-form (2160×3840 Shorts), minimum 640 px, 16:9 (9:16), 50 MB on desktop. Design at
  feed size, check it at 640 px.
- **The promise is the contract with the first 30 seconds.** YouTube reads a low intro as the opening
  failing to match thumbnail and title, and offers two remedies: change the packaging, or change the
  first 30 seconds (docs/research/youtube.md#4-retention-mechanics). A pair that promises what the
  video does not pay off early is not a packaging problem to fix later.
- **The description.** `platforms.youtube.formats.long.limits.description` = 5,000 characters; the
  first lines show before "Show more" (docs/research/youtube.md#3-packaging) and search terms match
  the description text (docs/research/youtube.md#5-search--seo). Lines one and two are a second pitch
  carrying the query's words; the rest is chapters, links, credits.
- **Chapters.** First timestamp 00:00, at least three ascending, each at least 10 seconds
  (docs/research/youtube.md#3-packaging). Set them on beat boundaries only — a chapter through a
  beat hides the seam the retention graph is about to show.
- **Hashtags.** `platforms.youtube.limits.hashtags` = 60 is the ceiling, not the plan: at most three
  are shown beside the title (docs/research/youtube.md#3-packaging), so choose the three that name
  the subject. Above 60, YouTube ignores every hashtag on the video.
- **The pinned comment.** One at a time, a new pin replacing the old; on mobile viewers expand
  comments to see it (docs/research/youtube.md#3-packaging). It is a question that produces replies,
  or the correction the description cannot hold — not a second description. **End screens** sit in
  the last 5–20 seconds at 16:9 (same section); place one only after the payoff, never over it.

Fill `references/packaging-worksheet.md` before uploading; it is the literal version of this section.

## The first 30 seconds

YouTube's only official retention unit is the intro: the share still watching after the first 30
seconds. The same report defines spikes as rewatch or share, dips as abandon or skip, and states that
audience size typically decreases over the length of the video
(docs/research/youtube.md#4-retention-mechanics). Read the graph as a shape: a cliff at one second is
a decision, a slope over many seconds is accumulation.

What to cut, in order:

1. Any restatement of the title or promise. The card already made it; the video owes the payoff.
2. Any greeting, credential or channel business before the thumbnail's object appears on screen.
3. Any still frame of the thing the thumbnail already showed. It has to move, change or be destroyed;
   the viewer came to see what happens to it.
4. Any setup that previews the answer before the payoff beat.

Then hold one debt across the 30-second line. Beat names, boundaries and the seam inventory come from
`skills/retention-script/SKILL.md`, which declares itself canonical; this skill adopts its long-form
names unchanged and overrides none: Cold open, Promise and roadmap, Act I setup, Act I payoff, Re-hook
I, Act II proof, Countercase, Act II payoff, Re-hook II, Act III payoff, Landing. On the ten-minute
reference the 0:30 line falls inside **Promise and roadmap** (0:20–0:50), so that beat must carry an
open question across it; a roadmap that only lists topics is the seam there. A low intro read is a
packaging/intro mismatch or a missing debt, not evidence that "the thumbnail failed".

Length evidence is directional: one 5'51" cut to 2'33" moved average percentage viewed from 16% to
42%, a single-video case study (docs/research/youtube.md#4-retention-mechanics). Treat it as
permission to cut, not a target; cut beats that hold no debt before adding energy.

## Shorts

**The signal is staying, not clicking.** The documented metric is "Stayed to watch" — viewers past
the initial seconds — and engaged views exclude loops entirely, while public views count every start
and replay (docs/research/youtube.md#2-shorts-mechanics). Abandonment is front-loaded: in one
measurement of 100 Shorts watched by 50 users, roughly 70% of sessions ended before 20% of the
duration (docs/research/youtube.md#4-retention-mechanics).

**Do not set a swipe threshold.** The "Viewed vs. swiped away" label exists in a YouTube community
video, but no Help page publishes a cutoff and every "swipe-away above X%" figure traces to forum
replies (docs/research/youtube.md#7-what-is-not-evidenced). You get a shape and a comparison against
your own Shorts, not a gate.

**The loop.** Replays enter the public view count but not engaged views, and no official statement
says a loop is rewarded — loop-as-ranking-win is inference
(docs/research/youtube.md#2-shorts-mechanics). Build it because it gives a reason for one more pass:
the last frame re-reads the first, so the restart is the natural next action rather than a trick.

**A clip and a feed Short are different builds.** A clip starts mid-context: the face is already
talking, the premise lives in the long video, the edit assumes the viewer saw it. A feed Short opens
on the frame that carries the whole premise — object, change and gap in one image — because nothing
on screen explains it and the previous Short gave no context. The clip starts at the payoff moment;
the feed Short starts at the frame that makes the promise.

**The honest position on conversion.** No official statistic links Shorts to long-form viewing, and
the largest independent measurement runs the other way: across 250 creators with at least 100k
subscribers, mean long-form views per channel fell by 743,589 after the first Short (p=0.011),
significant for long-form-heavy creators (−920,189, p=0.005) and not for Shorts-heavy ones
(−163,813, p>0.05) (docs/research/youtube.md#2-shorts-mechanics). An association, not a mechanism;
subscriber migration was not measured, so "Shorts subscribers don't watch long-form" is unproven
either way. Brief a Short for the feed's own machine, and label any conversion plan a hypothesis.
Watch hours differ too: Shorts-feed hours do not count toward the 4,000, and the Shorts route is
1,000 subscribers plus 10M qualified Shorts views in 90 days
(docs/research/youtube.md#7-what-is-not-evidenced).

**Packaging.** The Short's title is its caption and takes
`platforms.youtube.formats.short.limits.title` = 100 characters; it is a search surface, not an
on-screen card. Uploads cap at 1080p (docs/research/youtube.md#6-upload-limits). Beats: the
60-second skeleton in `skills/retention-script/references/beat-sheet-template.md` up to a minute,
the same names stretched above it. `references/packaging-worksheet.md` has the Shorts block.

## Search

YouTube publishes three ranking elements — relevance, engagement, quality — and no weight for any
field; the query can be matched in the title, description, transcript and chapter names, so say the
query's words in the video too (docs/research/youtube.md#5-search--seo). The five-step procedure and
the limits of what keyword tooling proves are in `references/search.md`. No title formula, tag count
or description trick is evidenced.

## Worked example

A 9:40 long-form: a solo operator moved a newsletter from daily to weekly and lost the replies. Beats
come from the ten-minute sheet in `skills/retention-script/SKILL.md`; packaging is built backwards
from the card.

| Field | Draft | Check |
|---|---|---|
| Thumbnail | phone, one notification row, "0 new replies", red | one object, readable at 640 px |
| Title | `Daily to Weekly Cost Me the Replies` (35/100) | first two words leave a gap: "daily to…" |
| Pair | image gives the object, words give the cost | no repeat, one video |
| Description, 1–2 | "The move saved four hours a week and the reply count is what paid for it. Here is the number that moved, and the rule the weekly send follows." | second pitch; query words "newsletter cadence" in line 3 |
| Chapters | 00:00 The reply count · 01:50 The number that moved · 03:00 The real problem · 05:00 The countercase · 06:20 What weekly costs · 08:00 The rule | six, ascending, each ≥10 s, each on a beat start |
| Pinned comment | "What would have to be true for you to go back to daily?" | a question that produces replies |
| First 30 s | Cold open 0:00–0:20 shows the falling count; Promise and roadmap 0:20–0:50 names the debts | one debt open across 0:30 |

The same idea as a feed Short, 42 seconds: frame one is the phone with the falling count, the last
frame the same phone with the weekly count, so the replay re-reads frame one. Caption
`The move that cost me 40% of my replies` (39/100). No title card is built for the frame — the feed
has no card.

## Failure modes

| Symptom | Cause | Fix |
|---|---|---|
| High CTR, low average view duration, impressions stalling | the pair promised what the first 30 s did not pay | rebuild the pair or the open (docs/research/youtube.md#4-retention-mechanics) |
| Low intro read and the fix is "new thumbnail" | packaging and first 30 s built separately | rebuild them as one contract; the intro metric catches the mismatch |
| Title and thumbnail say the same thing | the pair was written twice | image carries the object, words carry the turn |
| A Short opens on a talking face with no context | a clip republished as a feed Short | rebuild frame one around premise and gap |
| Someone quotes a swipe-away threshold | forum folklore | read your own Shorts' shape; no cutoff is published |
| A brief promises Shorts subscribers move to long-form | no statistic exists | label it a hypothesis; cite the 250-channel association |
| Chapters cut through a beat | timestamps set by topic, not structure | move them to `retention-script` beat starts |
| Description stuffed with keywords, ranking unchanged | no field weight is published | put the query where humans read it and say it in the video |
| A Short is judged by CTR | the long-form card applied to Shorts | judge stayed-to-watch and engaged views |

## References

- `references/packaging-worksheet.md` — fill before any long-form upload or Short; holds the literal
  fields, the character keys, the pair test, the chapter check and the clip/feed field.
- `references/search.md` — read when the video is made for search rather than the feed: the three
  ranking elements, the five-step query procedure, and what keyword tooling does not prove.

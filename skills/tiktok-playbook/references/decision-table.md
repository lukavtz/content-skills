# Decision table — the seven calls, expanded

One block per decision. Each block records the options, the disposition of the evidence with the
research's own tag (**D** documented by TikTok, **M** measured by a third party over a stated
sample, **P** practitioner inference), the call this skill makes, and the falsifier: the
observation that would reverse the call. A decision whose evidence is P is written down as a
hypothesis with a metric attached, never as a rule.

All section references are to `docs/research/tiktok.md`; each block names its anchor below.

---

## 1. Length

Anchor: `docs/research/tiktok.md#2-video-length-vs-completion`.

| Option | Evidence for | Evidence against | Tag |
|---|---|---|---|
| 15–30 s | Highest engagement per view of any bucket, 6.00% | Lowest measured median views, 1,000 | M §2 |
| 30–60 s | — | Lowest engagement in the study, 4.20% | M §2 |
| 120–180 s | Highest measured median views, 11,136 — the study's "11x" | Long bucket dominated by accounts that chose to make long videos | M §2 |
| > 180 s | Engagement recovers to 5.90% | The study publishes no median-view figure for this bucket | M §2 |
| 600 s in-app / 3,600 s uploaded | Hard ceiling, machine-enforced | These are caps, not advice | D §4 |

Documented mechanism: completion is TikTok's own example of a strong signal (D §1) and watch time
is "time spent viewing" (D §1); Creator Academy says "well-crafted, long-form content thrives on
the For You feed" (D §2). No A/B test is published and TikTok never states that length is boosted
(M §2).

**Call.** Choose the runtime the debts need; if it lands in the 30–60 s bucket, move to the nearest
beat boundary above or below. Prefer the short bucket when the channel's finish rate is unknown,
because the short cut is the cheaper experiment. **Falsifier:** the channel's own finish rate stays
flat or rises while runtime grows and engagement per view holds — then the bucket is irrelevant for
that account and only the trade within it matters.

**Refused.** "7 seconds is best." No study places an optimum at seven seconds; the shortest
measured bucket is 15–30 s (M §2). "Completion benchmarks by length" (e.g. 80% under 15 s) are
invented tiers (§8).

---

## 2. Hook shape

Anchor: `docs/research/tiktok.md#3-the-hook-window`.

| Option | Right when | Cost | Tag |
|---|---|---|---|
| Terminal state | the result is visible in one frame | the route has to be withheld for the whole runtime | P §3 |
| Cost already paid | a documented failure and its repair exist | needs a real receipt; invented cost is bait | P §3 |
| Consensus break | the channel holds a defensible position the audience disputes | forfeits the half of the audience that agrees with the belief | P §3 |
| Counted promise | the material holds that many parallel items | the count must actually pay out or the last items feel padded | P §3 |
| Mid-action | a real scene has a visible turn | needs footage of the turn, not a re-enactment | P §3 |

TikTok's only hook statement is advice, not a threshold: "Hook viewers in the first three seconds"
with questions, suspense and strong visuals (D §3). Hook mechanics are inference (P §3); the
"70% must survive 3 seconds" threshold is folklore, and the ad-sample 63%-in-first-3-seconds figure
is ad creative research, not organic (D, ad sample §3).

**Call.** Pick the family whose proof the material already holds; never stage the proof to fit a
family. **Falsifier:** first-second retention on the channel's own graph does not move when the
family changes — then the hook is not the constraint and the promise is.

---

## 3. Sound choice

Anchor: `docs/research/tiktok.md#6-sound-and-music`.

| Option | Documented position | Tag |
|---|---|---|
| Original audio with a voice | Attachable by other users, so a sound is a distribution surface; sounds are a video signal and a search object | D §6 |
| Licensed track (Commercial Music Library) | 600,000+ pre-cleared tracks; the only library Business Accounts see; general library "risks copyright infringement" | D §6 |
| Trending sound | Feed "generally won't show two videos in a row made with the same sound"; over-used sounds replaced for variety | D §6 |

**Call.** Voice-first original audio when the spoken line carries the promise; a licensed track
when there is no speech; a trending sound only when the video answers that sound's own format
rather than borrowing its reach. **Falsifier:** a controlled comparison on one account showing a
trending sound lifting reach at equal completion — none is published (§6), so the call stands
until the channel measures one itself.

**Refused.** "Trending sounds get 47% more reach." No TikTok page quantifies a lift and the figure
traces to no study (D §6).

---

## 4. Caption

Anchor: `docs/research/tiktok.md#7-search--seo`.

| Decision | Value / rule | Tag |
|---|---|---|
| Ceiling | 2,200 UTF-16 runes via the Content Posting API (`platforms.tiktok.formats.video.limits.caption`) | D §4 |
| In-app ceiling | 4,000 reported, no TikTok page states it — do not build to it | P §4 |
| Search role | keywords in the video, subtitles and captions; "irrelevant text stacking" hurts traffic | D §7 |
| First line | the gap, written for the expansion tap — see `hook-engine` | P §3 |

**Call.** Keyword-first, one claim, length set by the gap and not by the cap. **Falsifier:** a
search-term report shows the caption contributing no impressions on a keyword the video covers —
then the caption is doing nothing and the subtitle track is the field to fix.

---

## 5. Hashtags

Anchor: `docs/research/tiktok.md#4-concrete-limits`.

| Decision | Value / rule | Tag |
|---|---|---|
| Count | five in app since mid-2025, **scheduler-reported**; the API does not enforce it | M §4, low confidence |
| Reach | +11% (9.6–13.2%) on 9.5M posts, ~18% at five, 64% of accounts gaining | M §7 |
| #fyp / #foryou | no TikTok statement that either reaches the feed; the feed is the default surface | P §8 |
| Stacking | irrelevant tags count as "irrelevant text stacking" | D §7 |

**Call.** Three to five tags, each naming something the video is about, no generic reach tags.
**Falsifier:** the same-account comparison stops showing a gain at five for this channel — then the
count is noise and the tags are only search terms.

The count is low confidence by construction: two third-party tools reported it and one large study
confirmed it indirectly by excluding six-plus posts (M §4). Do not describe it to a client as a
TikTok rule.

---

## 6. Text overlay

Anchor: `docs/research/tiktok.md#7-search--seo`.

| Decision | Position | Tag |
|---|---|---|
| Character cap | none documented | §4 |
| Search role | subtitles are a documented input; an auto-caption track is the cheapest way to supply them | D §7 |
| First-frame text | carries the gap for a muted viewer, a second angle on the spoken line | P §3 |
| Reading speed | no platform number; the constraint is legibility at scroll speed | — |

**Call.** Burn in a caption track plus one claim per beat; never a transcript of the spoken line in
the opening frame. **Falsifier:** muted-view retention equals sound-on retention — then the overlay
is not load-bearing and can be reduced to the one claim.

There is no overlength check to run because TikTok documents no cap (§4). The only check is a
human one: read the frame at phone size.

---

## 7. Loop vs hard ending

Anchor: `docs/research/tiktok.md#1-ranking-signals`.

| Option | Mechanism | Tag |
|---|---|---|
| Loop back to frame one | targets completion and the rewatch after it; "replay" is not a documented separate field | D §1 |
| Hard ending, one ask | the ask follows the payoff and points at the next video; one ask only | P §3, `retention-script` |

Documented: finish and favourite are predicted interactions, and a viewer "finish[ing] watching"
is the strong-signal example (D §1). Undocumented: a replay score, a completion threshold, a lift
from looping.

**Call.** Loop when the last frame can re-read frame one in one visible change; hard-end when the
video taught a procedure or proves a result that deserves a save or a next-video pointer. Never
both. **Falsifier:** replay counts in the channel's analytics do not rise on loop cuts relative to
hard endings at equal finish rate — then the loop is only a style.

**Refused.** "Wait for it" copy that withholds the payoff to force a rewatch. It opens a debt the
video does not pay; that is the S2 seam, not a loop.

---

## 8. Series vs one-off

Anchor: `docs/research/tiktok.md#5-cadence-and-timing`.

| Option | Evidence | Tag |
|---|---|---|
| Series, numbered | follow and profile visit are predicted interactions | D §1 |
| One-off | no entry cost; each video stands alone | — |
| Cadence | 2–5 posts/week → up to 17% more views per post; 6–10 → 29%; 11+ → 34%; median views flat 489 → 459 | M §5 |
| Best posting hour | no TikTok statement; the two largest studies contradict each other | M §5, §8 |

**Call.** Series when the material supports more than one debt on the same promise and each
episode pays its own. One-off when the promise completes in one video. **Falsifier:** episodes 2..n
finish below episode 1 at the same length — the series is leaking the entry cost, not compounding.

Post more often, because the ceiling rises even when the median does not (M §5, D §5). Never state
an hour: the evidence for timing is weak and contradictory, and TikTok documents none (§5, §8).

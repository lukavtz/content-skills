# Growth loops — evidence base

Every platform runs one loop: a **stop** (the feed serves you), a **stay** (the viewer does not leave), a
**payoff** (the promise is paid), a **carry** (the viewer puts you in front of more people). Platform limits
live in the platform files; this file states mechanisms. Anchors are stable — link a section.

## 1. Attention economics

All four score one primitive, seconds held against seconds available, but name it differently.

- **TikTok** ranks on "content you like, share, comment on, and **watch in full or skip**", and states
  that "user interactions, which may include **the time spent watching a video**, are generally weighted
  more heavily" than content or user information
  ([TikTok Support](https://www.tiktok.com/support/faq_detail?id=7655285288050104852)).
- **YouTube** uses "viewing behaviour, likes, dislikes, subscriptions and feedback, including from
  **satisfaction surveys**", plus channel reputation
  ([YouTube — Recommendations](https://www.youtube.com/howyoutubeworks/recommendations/)). Watch behaviour
  is one input; a click people regret does not carry a video.
- **Instagram/Threads** normalise: watch time, likes **per reach**, sends **per reach**
  ([ZoomSphere on Mosseri](https://www.zoomsphere.com/blog/instagram-algorithm-2026-what-actually-gets-reach)).
  Per-reach rates let a small account outrank a large one and make raw counts the wrong dashboard.
- **Meta** published the oldest version in 2014: ranking partly on "how long people spend reading an
  article **away from Facebook**" and "the ratio of people clicking … compared to people discussing and
  sharing" ([Meta — Click-baiting](https://about.fb.com/news/2014/08/news-feed-fyi-click-baiting/)).

| Proxy | Measures | Reported as |
|---|---|---|
| **Stay rate** | share of feed impressions that did not scroll past | Shorts "Viewed vs. swiped away" ([YouTube Help](https://support.google.com/youtube/answer/12942217)) |
| **Dwell / AWT** | seconds held per view | native analytics everywhere |
| **Completion** | share reaching the end, relative to length | TikTok, YouTube, Reels |
| **Action per reach** | likes/saves/sends ÷ reach | Instagram's per-reach framing |

**Counting trap.** A view is not a view: Instagram changed public "views" to impressions in 2025, inflating
apparent growth before behaviour changed
([Socialinsider](https://www.socialinsider.io/social-media-benchmarks)). Compare each metric against the
account's own baseline in the same format, never across platforms.

## 2. Hook mechanics

A hook raises the expected value of the next ten seconds above the cost of leaving. Four mechanisms are cited,
with uneven evidence.

**Curiosity gaps are an inverted-U, not a maximum.** The largest field test available — 8,977 headline
experiments from a 27,616-experiment corpus — finds clickthrough maximised at *middling* concreteness: "when the
baseline headline is too vague, higher headline concreteness increases clickthrough rates … when headlines are
too concrete, higher headline concreteness decreases" them ([Nature Scientific Reports
2024](https://www.nature.com/articles/s41598-024-81575-9)). A gap too large reads as noise; the same study is
the citation against monotone "be more specific".

**Self-relevance works on memory.** Self-referenced material is remembered better in the majority of studies,
surviving meta-analysis ([Symons & Johnson, via PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3226761/)): an
argument for *whose* problem the hook names, not for a formula.

**Pattern interrupts capture involuntarily.** Novel stimuli elicit an orienting response — inhibition of ongoing
activity, then attention to the source ([Barceló et al. 2002](https://pubmed.ncbi.nlm.nih.gov/12395085/)).
Capture is not retention: it decays, and a second interrupt competes with the first.

**Open loops are weaker than folklore.** A 2025 meta-analysis found **no memory advantage** for unfinished
tasks, only "a general tendency to **resume**" them
([Zeigarnik](https://en.wikipedia.org/wiki/Zeigarnik_effect)). An open loop is a return prompt across sessions,
not a memory trick inside one video, and it cannot carry a weak body.

**Clickbait decays, structurally.** Meta penalised clicks without dwell or engagement, and 80% of surveyed users
preferred headlines that let them decide *before* clicking ([Meta
2014](https://about.fb.com/news/2014/08/news-feed-fyi-click-baiting/)); sensational headlines also lower source
credibility, most for sources starting low ([Hurst
thesis](https://mospace.umsystem.edu/bitstreams/b3230a0a-83e6-4eac-9600-9e590849fe7b/download)).

**A hook is a promise the body must pay.** YouTube says a strong first 30 seconds "could mean … the content in
the first 30 seconds matched the viewer's expectation of the video's thumbnail and title" ([Key
moments](https://support.google.com/youtube/answer/9314415)). Hook and packaging are one contract; the body is
the settlement. Over-promise and the curve turns a good opening into a worse video than no hook at all.

## 3. Retention structure

**Value density** = payoff per unit of time, not per video. YouTube's curve vocabulary makes it measurable: flat
segments mean "viewers are watching that part … from start to finish", **dips** mean "abandoning or skipping",
**spikes** mean rewatch or share ([YouTube Help](https://support.google.com/youtube/answer/9314415)). A flat
segment followed by a cliff is a dense section followed by filler. "Videos … generally taper off", so a monotone
decline is the null hypothesis and only *changes in slope* carry information: "retention fell 40%" is not a
finding until compared with the account's typical curve and same-length uploads.

**The mid-content dip** (practitioner, labelled): a second drop where setup has ended and payoff has not arrived
([TubeAnalytics](https://www.tubeanalytics.net/blog/youtube-retention-curve-analysis-guide),
[ByteCap](https://www.bytecap.io/blog/optimal-short-form-video-length-retention-analysis)). The caveat is also
practitioner: a dip "does not establish why people left … or whether a cut caused the change"
([Loopdesk](https://loopdesk.ai/blog/audience-retention-and-the-retention-cliff)) — a question, not a diagnosis.

**Chunking has independent evidence.** Across 6.9 million MOOC video sessions, median engagement was at most ~6
minutes regardless of total length, and shorter segments held better ([Guo, Kim & Rubin
2014](https://www.researchgate.net/publication/262393281_How_video_production_affects_student_engagement_An_empirical_study_of_MOOC_videos)).
Instructional video, not feeds: transfer as direction (shorter units, earlier payoff), not as a duration.

**Open-loop closing.** A loop opened at second 3 closes before the next competing stimulus — on a feed, the next
item, one scroll away. Close the primary loop by halfway, open a smaller second loop for the back half.
Sequencing is craft; the evidence under it is the resume effect plus the dip signature.

**The ending drives the next action.** YouTube's Up Next uses the current video's topic and the viewer's history
to continue a session ([Recommendations](https://www.youtube.com/howyoutubeworks/recommendations/)). The
practitioner formulation — reward completion or tee up the next item ([Paddy Galloway,
practitioner](https://www.linkedin.com/posts/paddy-galloway-459b8913a_biggest-youtube-update-in-years-video-activity-7508544658197893120-xjxq))
fits that and explains "one more video" sessions.

## 4. Repurposing

**Survives translation:** the claim, the story, the numbers, the objection, the example, who it is for. **Does
not:** pacing, audio, on-screen text conventions, the in-media hook, the title/thumbnail contract, the first
line of text, the implicit length expectation.

The modality evidence is permissive about *information* and silent about *packaging*: immediate comprehension is
equivalent across text, video and subtitles ([ScienceDirect
2021](https://www.sciencedirect.com/science/article/abs/pii/S0360131520302323)), and a 2025 think-aloud study
found no significant difference between expository text and video ([van Zeijts et al.
2025](https://www.tandfonline.com/doi/full/10.1080/0163853X.2025.2522639)). The idea transfers; the asset does
not.

| Claim | Status | Evidence |
|---|---|---|
| Instagram reduces distribution of visibly watermarked, recycled video | **Documented guidance** | "simply stitching together clips or adding a watermark does not qualify as materially edited content"; repost instead ([Instagram Help](https://help.instagram.com/1800814370401535/)); other-app content is not demoted *unless* watermarked ([summary](https://www.zoomsphere.com/blog/instagram-algorithm-2026-what-actually-gets-reach)) |
| Watermarked TikTok exports underperform on YouTube | **Unproven** | YouTube publishes no third-party-watermark policy; it only watermarks its own downloads ([TechCrunch 2022](https://techcrunch.com/2022/08/18/youtube-shorts-will-start-adding-watermarks-to-discourage-cross-platform-sharing/)) |
| Cross-posting to Threads is penalised | **Unproven** | No platform statement, no dataset; Threads help describes feeds, not penalties ([Threads Help](https://help.instagram.com/2249022798820145/)) |
| "Adapted cross-posts land within 10–15% of native" | **Unverified** | Agency blogs, no method or sample ([cross-post.app](https://cross-post.app/blog/is-cross-posting-worth-it)) |

Safe rule: rebuild the three entry artefacts — stop cue, first-90-seconds promise, carry action — and reuse the
middle. Remove watermarks regardless: cost zero, downside documented on one platform and unmeasured elsewhere.

## 5. Cadence and compounding

**Frequency raises the ceiling, not the floor.** Buffer's fixed-effects analysis of 11.4M TikTok posts from
150k+ accounts (each account compared with itself, follower count controlled) found +17% views per post at
2–5/week vs 1/week, +29% at 6–10, +34% at 11+ — while **median** views stayed near 500 at every cadence and p90
rose 3,722 → 14,401
([SEJ](https://www.searchenginejournal.com/study-shows-2-5-weekly-tiktoks-deliver-biggest-view-increase/558641/),
[Buffer](https://buffer.com/resources/how-often-should-you-post-on-tiktok/)). Author: "TikTok is heavy-tailed.
You only need one post to pop off. Posting more just increases your odds." Volume is sampling, not quality; 5 →
10 adds 12 points, not 17. Caveat: Buffer's own SMB-skewed customers.

**Volume without quality does not pay.** Metricool's 317M-post study reports brands posting "a third more videos
on TikTok, yet ended up with fewer monthly views" ([Metricool 2027](https://metricool.com/social-media-study/)).

**Long-form is a different loop.** Buffer's YouTube guidance is weekly, and its cited study found "three times a
week or five times a day didn't significantly increase engagement compared to once weekly"
([Buffer](https://buffer.com/resources/social-media-frequency-guide/)). Formats with a search tail do not take a
feed cadence.

**Account age.** No platform publishes an account-age effect and none of these datasets isolates one. What the
data shows is format mastery plus a heavy tail — both look like "the account got better" without being one.

**"The first 30 posts don't count." Killed as folklore.** No threshold at 30, 50 or 100 exists. TikTok's Account
Check audits the last 30 posts, but as a *moderation* audit — removed or restricted posts — not a growth gate
([NBK
Social](https://www.nbksocial.com/journal/tiktok-account-check-why-your-video-is-not-on-the-for-you-feed/)).
Defensible version: early posts are cheap experiments, outcomes are heavy-tailed, and the early work teaches the
format.

**What compounds:** a searchable/saveable library, a subscriber base that skips the cold-start coin flip, and
format mastery. Counterweight: Mosseri reports a growing share of reach comes from recommendations to
non-followers, so followers are a head start, not a moat.

## 6. Measurement discipline

| Format | Leading (judge at 48h+) | Lagging (judge weekly) |
|---|---|---|
| Short video | stay rate, 3-second hold, completion | follows per 1,000 views, profile visits |
| Long video | intro retention (0:30), CTR | subscribers per 1,000 views, returning viewers |
| Text post | replies per reach, saves | follows, DM sends |
| Channel post | views per post vs subscriber base, forwards | subscriber growth, notification-enabled share |

Saves and shares lead follows because they are decisions to *keep or pass on*, made while the post is in front
of the viewer; a follow is a decision about the account, made later. Sends reach non-followers
([ZoomSphere](https://www.zoomsphere.com/blog/instagram-algorithm-2026-what-actually-gets-reach)).

**Run experiments like experiments.** (1) One variable per test — hook, packaging, length, or cadence. (2) Keep
a control: the previous best variant stays in rotation. (3) n ≥ 2 per arm and enough volume for the metric to
move — separating 30% from 35% completion at 80% power, α=0.05 needs ~1,200 views per arm [computed, not a
platform claim]. (4) Fix the metric before the run; repeated checks inflate false positives unless sequential
methods are used ([Johari et al.
2017](https://www.semanticscholar.org/paper/Peeking-at-A-B-Tests%3A-Why-it-matters%2C-and-what-to-Johari-Koomen/b8b8c4627bf9bea8118a098f7dcd1612603f4795)).
(5) Use native A/B where offered — YouTube Test & Compare runs three titles or thumbnails on one video
([SEJ](https://www.searchenginejournal.com/youtube-title-a-b-testing-rolls-out-globally-to-creators/562571/)).

**The day-1 trap, in three parts.** Retention "typically takes 1–2 days to process", and Key Moments need ≥60 s
and ≥100 views ([YouTube Help](https://support.google.com/youtube/answer/9314415)); CTR swings widest under a
week old or under 100 views ([YouMind,
practitioner](https://youmind.com/blog/good-youtube-ctr-and-average-view-duration-benchmarks-guide)); and Shorts
are "continuously resurfaced … over days or even weeks", so the first hours sample subscribers, not the
distribution ([Buffer](https://buffer.com/resources/best-time-to-post-on-youtube/)).

Rule: **no verdict before 48 hours and 100+ views; no cadence or strategy verdict before 2–4 weeks of posts**,
always against the account's own baseline of the same length and format.

## 7. Failure taxonomy

Read the row whose signature matches; do not apply the whole list.

| # | Failure | Metric signature | Fix direction |
|---|---|---|---|
| 1 | **Weak hook** — no reason to stop | low stay rate / high early swipe; steep drop in first 1–3 s | rewrite first frame and first spoken clause to name the payoff; §2 |
| 2 | **Promise mismatch** — hook sells a different video | good stay rate, then a cliff inside 30 s; high CTR with poor intro retention | align title/thumb/first line with the body's payoff; §2 |
| 3 | **Wrong audience** — right content, wrong feed | good completion among viewers but heavy-tailed delivery: flat median, rare spikes; comments from the wrong segment | change topic cluster, hook language, or surface; §5 |
| 4 | **Wrong format** — medium fights message | good dwell, low shares/saves; demo flattened into text or argument flattened into video | move the payload: demo → video, argument → text, reference → saveable post; §4 |
| 5 | **No payoff** — loop never closes | gradual decline, late dip, almost no completion; spikes only where the promise is restated | move the answer earlier, cut setup, close the primary loop by halfway; §3 |
| 6 | **Bad pacing** — density collapses mid-piece | flat opening, one steep mid-content dip, recovery after | cut or compress the segment; split into two units; §3 |
| 7 | **No reason to follow** — one-off, no throughline | high views, near-zero follows per 1,000 views, low profile visits | explicit next-episode promise, recognisable series frame; §6 |
| 8 | **No reason to share** — private value | decent completion, weak saves and sends per reach; comments say "useful" but nobody forwards | name who it is for, give a reusable artefact, or make the claim arguable; §1, §6 |

**One row per post**: a video that is both a weak hook and a promise mismatch cannot be diagnosed from one curve
— fix the earliest signature. **A signature is a hypothesis**: dips do not say why a viewer left
([Loopdesk](https://loopdesk.ai/blog/audience-retention-and-the-retention-cliff)); the fix direction is what the
next experiment tests.

## Numbers table

| Figure | Value | Meaning | Source |
|---|---|---|---|
| TikTok views/post by cadence | +17% (2–5), +29% (6–10), +34% (11+) vs 1/wk | ceiling rises | [SEJ / Buffer](https://www.searchenginejournal.com/study-shows-2-5-weekly-tiktoks-deliver-biggest-view-increase/558641/) |
| Headline experiments | 8,977 of 27,616 | concreteness is inverted-U | [Nature 2024](https://www.nature.com/articles/s41598-024-81575-9) |
| Users preferring informative headlines | 80% | clickbait is a minority taste | [Meta 2014](https://about.fb.com/news/2014/08/news-feed-fyi-click-baiting/) |
| MOOC median engagement | ≤6 min per video, any length | chunk instructional video | [Guo et al. 2014](https://www.researchgate.net/publication/262393281_How_video_production_affects_student_engagement_An_empirical_study_of_MOOC_videos) |
| Study scale | 11.4M posts / 150k accounts; 317M / 2.2M | large-N, proprietary | [SEJ](https://www.searchenginejournal.com/study-shows-2-5-weekly-tiktoks-deliver-biggest-view-increase/558641/), [Metricool](https://metricool.com/social-media-study/) |

## Confidence

**Platform-documented (high).** Dwell and "watch in full or skip" as TikTok ranking factors; YouTube's
viewing-behaviour-plus-satisfaction model, "Viewed vs. swiped away", its intro/30-second reading and 1–2 day
lag; Meta's dwell and click-to-engagement criteria; Instagram's watermark/material-edit guidance and per-reach
framing. Load-bearing; quotable in skills.

**Peer-reviewed or large-N (medium-high).** The concreteness inverted-U; arousal-driven sharing ([Berger &
Milkman 2012](https://journals.sagepub.com/doi/10.1509/jmr.10.0353)); self-reference memory; the Zeigarnik
re-analysis, which *weakens* the folklore; MOOC six-minute engagement; equivalent text/video comprehension; the
Buffer and Metricool datasets — large and method-explicit, but proprietary samples, business-skewed, and
correlational where they claim frequency effects.

**Practitioner measurement (medium, labelled).** Mid-content dip, open-loop placement, ending design, "no
verdict before 48h/100 views": consistent across practitioners and platform docs, no published dataset.

**Unproven — treat as open.** Penalties for cross-posting to Threads or third-party watermarks on YouTube;
account-age effects; the "first 30/50/100 posts" threshold; the "10–15% of native" figure; a universal
completion benchmark. Platform files carry only what the platform documents, with a source.
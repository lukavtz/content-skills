# YouTube — evidence base

Shorts and long-form. Official documentation first (YouTube Help, YouTube blog, Data API), then measurement
studies. Every number was read in the cited page; inferences are marked. "Documented" = stated by YouTube;
"folklore" = creator repetition with no primary source.

## 1. How YouTube says recommendations work

YouTube names signals, not a formula: "clicks, watchtime, survey responses, sharing, likes, and
dislikes" from "over 80 billion pieces of information we call signals"; watchtime added in 2012 caused
"an immediate 20% drop in views", accepted as the price of better recommendations, and "valued watchtime"
comes from 1–5 star surveys where only 4–5 stars count
([blog.youtube](https://blog.youtube/inside-youtube/on-youtubes-recommendation-system/)).

Help is more operational: when a video is recommended, the system observes whether viewers "choose to
watch it, ignore it, or click 'not interested'?", then "whether or not viewers stick around", using "both
avg. view duration and avg. % viewed as signals to inform ranking", then likes and survey results
([Search & discovery tips](https://support.google.com/youtube/answer/11914225)). Home ranks on
**performance** plus **watch/search history**; the system "doesn't promote videos to your audience but
rather finds videos for your audience" ([Performance FAQ](https://support.google.com/youtube/answer/141805)).

| Claim | Status |
|---|---|
| Watch time and average % viewed rank videos | Documented ([11914225](https://support.google.com/youtube/answer/11914225)) |
| Satisfaction surveys are a signal | Documented ([blog](https://blog.youtube/inside-youtube/on-youtubes-recommendation-system/)) |
| Likes/dislikes rank videos | Weak: "Somewhat... some of the hundreds of signals" ([141805](https://support.google.com/youtube/answer/141805)) |
| Session watch time is a named signal | **Not documented** |
| One CTR number gates distribution | **Folklore** — §7 |
| Subscriber count boosts reach | **Folklore** — signals are "video and audience-level" ([141805](https://support.google.com/youtube/answer/141805)) |

**The Shorts/long-form split is in the metrics, not in a separate algorithm.** The long-form key metrics
card shows "views, average view duration, impressions, and impressions click-through rate"; the Shorts card
shows "views, likes, and subscribers" — no impressions, no CTR — with engagement reported as "the percentage
of times viewers stayed to watch past the initial seconds"
([content performance](https://support.google.com/youtube/answer/12220281)). Long-form funnel: impression →
CTR → average view duration. Shorts funnel: autoplay start → stayed-to-watch → engaged view → loop.

## 2. Shorts mechanics

**What a view counts.** Since 31 March 2025 "Views will count the number of times a Short starts to play
or replay, with no minimum watch time requirement"; the old metric survives as "Engaged views"
([Get started creating Shorts](https://support.google.com/youtube/answer/10059070)), a change extended to
all formats in November 2026 with co-view estimates for TV
([engagement metrics](https://support.google.com/youtube/answer/2991785)). Engaged views are viewers who
"stayed to watch past the initial seconds, **not including any loops**", and Shorts average view duration
counts only "among those who stayed to watch" ([12220281](https://support.google.com/youtube/answer/12220281)).
So public Shorts views inflate with autoplay and replays; engaged views and "Stayed to watch" are the
retention metrics.

**Swipe-away.** The documented signal is the positive one, "Stayed to watch"; the "Viewed vs. swiped away"
label appears in a YouTube community video title
([community video](https://support.google.com/youtube/community-video/273390203/new-youtube-shorts-metric-viewed-vs-swiped-away))
but no Help page publishes a threshold, and every "swipe-away above X%" figure traces to forum replies (§7).

**Loops.** Replays enter the public view count ([10059070](https://support.google.com/youtube/answer/10059070))
but not engaged views ([12220281](https://support.google.com/youtube/answer/12220281)). No official statement
says a loop is rewarded; loop-as-ranking-win is inference.

**Remix and Stories.** Remix is documented and credited to the source
([remixed content](https://support.google.com/youtube/answer/10623810)); analytics carry "Remixed video" and
"Sound pages" ([12220281](https://support.google.com/youtube/answer/12220281)). Stories were shut down — no
new Story from 6/26/2023, live ones expired after 7 days
([announcement](https://support.google.com/youtube/thread/217640760)); Shorts "drive many times more
subscribers than Stories" among creators using both ([same](https://support.google.com/youtube/thread/217640760)).

**Shorts feed vs search.** Shorts surface in the Shorts feed, "in search results across YouTube", on Home,
in subscriptions and notifications ([10059070](https://support.google.com/youtube/answer/10059070));
analytics separates "Shorts feed", "YouTube search", "browse features", "external"
([12220281](https://support.google.com/youtube/answer/12220281)).

**Do Shorts subscribers convert to long-form?** No official statistic exists. The largest independent
measurement runs the other way: across 250 creators with ≥100k subscribers, mean long-form views per channel
fell by 743,589 after the first Short (Wilcoxon p=0.011) — significant for long-form-heavy creators
(−920,189, p=0.005), not for Shorts-heavy ones (−163,813, p>0.05)
([Rajendran et al., arXiv:2402.18208](https://arxiv.org/abs/2402.18208)). Subscriber migration is not
measured, so "Shorts subs don't watch long-form" stays **unproven**.

## 3. Packaging

- **Title**: 100-character limit ([Upload videos](https://support.google.com/youtube/answer/57407)); the
  Shorts flow repeats "title (max 100 characters)" ([10059070](https://support.google.com/youtube/answer/10059070)).
- **Description**: "maximum of 5000 characters"; first lines show before "Show more"
  ([description tips](https://support.google.com/youtube/answer/12948449)).
- **Thumbnails**: 3840×2160 video / 2160×3840 Shorts, minimum 640 px, 16:9 / 9:16, 50 MB desktop
  ([custom thumbnails](https://support.google.com/youtube/answer/72431)); API 50 MiB, 2 MiB for `Movies`
  ([thumbnails.set](https://developers.google.com/youtube/v3/docs/thumbnails/set)).
- **Chapters**: first timestamp 00:00, at least three ascending, each ≥10 seconds
  ([Video Chapters](https://support.google.com/youtube/answer/9884579)).
- **Hashtags**: "up to three hashtags that are considered most engaging will appear by your video title";
  above 60 hashtags, "we'll ignore each hashtag on that content"
  ([hashtags](https://support.google.com/youtube/answer/6390658)).
- **End screens**: last 5–20 seconds, up to four elements at 16:9, video ≥25 seconds
  ([end screens](https://support.google.com/youtube/answer/6388789)).
- **Pinned comment**: one at a time, replacing the previous; mobile viewers must expand comments
  ([comments](https://support.google.com/youtube/answer/6000964)).
- **Aspect/resolution**: 16:9 standard; encode 1080p at 1920×1080, 4K at 3840×2160
  ([aspect ratios](https://support.google.com/youtube/answer/6375112)). Shorts upload at "a maximum
  resolution of 1080p" ([10059070](https://support.google.com/youtube/answer/10059070)).

## 4. Retention mechanics

The only official number is a definition: the **intro** metric "tells you what percentage of your audience
still watched your video after the first 30 seconds". YouTube reads a low intro as the first 30 s failing
to match the thumbnail/title expectation and offers two remedies — change the packaging, or change the
first 30 seconds. The same report defines spikes (rewatch/share) and dips (abandon/skip) and states
"audience sizes typically decrease over the length of the video"
([key moments](https://support.google.com/youtube/answer/9314415)).

What measurement supports:

- Short-form abandonment is front-loaded: 100 Shorts watched by 50 users, "approximately 70% of viewing
  sessions end before reaching 20% of the video duration"
  ([Dagtas et al., arXiv:2603.22663](https://arxiv.org/html/2603.22663v1)); it cites earlier work over
  200,000 videos with average playback below 50%.
- Cutting length can raise the percentage viewed: one 5'51" video cut to 2'33" moved average percentage
  viewed from 16% to 42% ([Altman & Jimenez 2019](https://inria.hal.science/hal-02053300)) — a single-video
  case study, not a rule.
- CTR without duration is a trap: YouTube calls clickbait identifiable as "high CTR but low average view
  duration and lower than expected Impressions" ([CTR FAQs](https://support.google.com/youtube/answer/7628154)).

**Honest limit of measurability.** Retention is video-level only and takes 1–2 days to process
([9314415](https://support.google.com/youtube/answer/9314415)). "Pattern interrupts", "hook in 3 seconds",
"cut every N seconds" have **no primary-source support**; the documented unit is the 30-second intro plus
spike/dip events. Chapters have a 10 s minimum ([9884579](https://support.google.com/youtube/answer/9884579))
but no documented retention effect.

## 5. Search / SEO

YouTube publishes three ranking elements — **relevance**, **engagement**, **quality** — with relevance as
"how well the title, tags, description, and video content match your search query", engagement as "watch
time of a particular video for a particular query", quality as signals of "expertise, authoritativeness,
and trustworthiness" ([How YouTube search works](https://support.google.com/youtube/answer/16090438)). The
Performance FAQ gives the same triad ([141805](https://support.google.com/youtube/answer/141805)).

Transcripts count as "video content": captions are a documented, editable text layer
([captions](https://support.google.com/youtube/answer/2734796)), and "search terms are matched with the
video and the text in the description" ([12948449](https://support.google.com/youtube/answer/12948449)). No
page publishes a weight for title vs description vs tags vs transcript; tags are named but unweighted
([16090438](https://support.google.com/youtube/answer/16090438)).

**Keyword research evidence.** YouTube ships tooling and names it in its own advice. The Research tab
filters by "Watched by my viewers" and "Outlier Score", where 5x means five times the channel's previous
average ([Research tab](https://support.google.com/youtube/answer/17232321)); the description guide
recommends Research plus Google Ads Keyword Planner to "identify popular keywords and their synonyms"
([12948449](https://support.google.com/youtube/answer/12948449)). Trends surfaces "Content gaps where
viewers may be looking for more relevant or higher-quality Shorts"
([trends](https://support.google.com/youtube/answer/11962757)). These tools show demand and outliers; they
do not prove that keyword placement raises ranking.

## 6. Upload limits

| Item | Limit | Source |
|---|---|---|
| Duration | 15 min default, unlimited after verification; hard cap 256 GB or 12 h | [71673](https://support.google.com/youtube/answer/71673) |
| Shorts duration / classification | 3 min; square/vertical, uploaded on/after 15 Oct 2024 | [12779649](https://support.google.com/youtube/answer/12779649), [15424877](https://support.google.com/youtube/answer/15424877) |
| Shorts upload resolution | max 1080p | [10059070](https://support.google.com/youtube/answer/10059070) |
| Long-form encode | 1080p 1920×1080, 2160p 3840×2160, H.264/MP4 | [6375112](https://support.google.com/youtube/answer/6375112), [1722171](https://support.google.com/youtube/answer/1722171) |
| Title / description / thumbnail | 100 / 5000 chars; 50 MB, 3840×2160 or 2160×3840 | [57407](https://support.google.com/youtube/answer/57407), [12948449](https://support.google.com/youtube/answer/12948449), [72431](https://support.google.com/youtube/answer/72431) |
| API quota | `videos.insert` 100/day at 1 unit; `thumbnails.set` 50 units; 10,000 units/day default | [quota](https://developers.google.com/youtube/determine_quota_cost) |

The 3-minute change is dated: "Starting on October 15, you can upload Shorts up to 3 minutes long... applies
to videos that are square or taller in aspect ratio"
([Tall updates to Shorts](https://blog.youtube/news-and-events/tall-updates-coming-to-shorts/)). A Short
over one minute with any active copyright claim "will be blocked globally"
([15424877](https://support.google.com/youtube/answer/15424877)) — a licensing constraint, not a ranking one.

## 7. What is NOT evidenced

- **"CTR must clear N%".** YouTube publishes a distribution instead: "Half of all channels and videos on
  YouTube have an impressions CTR that can range between 2% and 10%", wider for videos under a week old or
  under 100 views, and warns against acting on small movements or testing several thumbnails on one video
  ([7628154](https://support.google.com/youtube/answer/7628154)).
- **"Upload at 3 p.m."** YouTube: "Publish time is not known to impact a video's long-term performance"
  ([141805](https://support.google.com/youtube/answer/141805)); timing advice survives only for Live/Premiere.
- **"Swipe-away above 40–50% kills distribution".** Only in community replies
  ([example](https://support.google.com/youtube/thread/439203789)); the documented metric has no cutoff
  ([12220281](https://support.google.com/youtube/answer/12220281)).
- **"First 3 seconds decide everything".** YouTube documents 30 seconds as the intro window
  ([9314415](https://support.google.com/youtube/answer/9314415)); three-second claims are creator inference.
- **"Subscriber count ranks videos".** The FAQ points to video- and audience-level signals
  ([141805](https://support.google.com/youtube/answer/141805)).
- **"Shorts watch hours count toward monetisation".** Explicitly false: Shorts-feed hours "won't count
  towards the 4,000 qualified public watch hours threshold"; the Shorts route is 1,000 subscribers + 10M
  qualified Shorts views in 90 days ([YPP](https://support.google.com/youtube/answer/72851)).
- **"Shorts cannibalise long-form".** A measured association, not a mechanism: long-form views fell for
  long-form-heavy creators after adoption ([2402.18208](https://arxiv.org/abs/2402.18208)).
- **"Session watch time is the master signal".** Absent from every cited source; the closest documented
  statement is per-video engagement plus viewer history ([11914225](https://support.google.com/youtube/answer/11914225)).

## Numbers table

| Metric | Value | Source |
|---|---|---|
| Signals used by recommendations / view drop when watchtime added (2012) | "over 80 billion" / 20% | [blog.youtube](https://blog.youtube/inside-youtube/on-youtubes-recommendation-system/) |
| Tabloid demotion / borderline drop (2019, US) | +0.5% over 2.5 months / 70% | [blog.youtube](https://blog.youtube/inside-youtube/on-youtubes-recommendation-system/) |
| Typical impressions CTR, half of channels | 2%–10% | [7628154](https://support.google.com/youtube/answer/7628154) |
| Impression registration / intro window | ≥50% visible >1 s / 30 s | [9314486](https://support.google.com/youtube/answer/9314486), [9314415](https://support.google.com/youtube/answer/9314415) |
| Chapters / hashtags above title | ≥3 timestamps, ≥10 s each / 3 | [9884579](https://support.google.com/youtube/answer/9884579), [6390658](https://support.google.com/youtube/answer/6390658) |
| End screen window | last 5–20 s; ≤4 elements; video ≥25 s | [6388789](https://support.google.com/youtube/answer/6388789) |
| Upload ceiling / default duration | 256 GB or 12 h / 15 min | [71673](https://support.google.com/youtube/answer/71673) |
| Shorts maximum | 3 min, square/vertical | [15424877](https://support.google.com/youtube/answer/15424877) |
| Shorts sessions ending before 20% | ~70% | [arXiv:2603.22663](https://arxiv.org/html/2603.22663v1) |
| Long-form views lost after first Short (mean) | 743,589 (p=0.011) | [arXiv:2402.18208](https://arxiv.org/abs/2402.18208) |
| Shorts vs regular views, same channel | 110× | [arXiv:2403.00454](https://arxiv.org/abs/2403.00454) |
| Shortening 5'51"→2'33" / `videos.insert` quota | APV 16%→42% / 100 calls at 1 unit | [Altman 2019](https://inria.hal.science/hal-02053300), [quota](https://developers.google.com/youtube/determine_quota_cost) |

## Confidence

- **High** — documented limits and definitions: the upload table, packaging numbers, view and engaged-view
  definitions, search ranking factors — single authoritative statements, read directly.
- **High** — the shape of the Shorts/long-form metric split (no impressions or CTR on the Shorts card;
  "Stayed to watch" instead), because the analytics documentation states it
  ([12220281](https://support.google.com/youtube/answer/12220281)).
- **Medium** — causal claims about retention levers: the 30-second intro is documented as a *measurement*,
  not proof that shortening an intro improves reach; the shortening example is n=1
  ([Altman](https://inria.hal.science/hal-02053300)).
- **Medium** — Shorts↔long-form interaction: one 250-channel study with a significant but correlational
  result ([2402.18208](https://arxiv.org/abs/2402.18208)); a 70k-channel, 15.8M-video study documents a
  110× view gap without testing conversion ([2403.00454](https://arxiv.org/abs/2403.00454)).
- **Low / excluded** — swipe-away thresholds, upload timing, three-second hooks, session-level ranking,
  subscriber-ratio effects. No primary source; kept only as named folklore in §7.
- **Not measured at all** — whether Shorts subscribers watch long-form, and the weight YouTube gives each
  search field. Both need internal data; no public figure exists.

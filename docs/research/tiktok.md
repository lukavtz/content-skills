# TikTok — evidence base

Evidence types: **D** = TikTok documents it (newsroom, help centre, Creator Academy, developer docs);
**M** = third-party measurement over a stated sample; **P** = practitioner inference with no TikTok
statement behind it. Where TikTok is silent the claim is marked P even when it is repeated everywhere.

## 1. Ranking signals

Two stages: eligibility, then a per-viewer prediction score. Videos that fail moderation are removed;
those that pass but suit no broad audience are "made ineligible for recommendation"; survivors are
scored and ranked into each feed
([D](https://www.tiktok.com/safety/en/policies-and-engagement/recommendation-system)).

TikTok names the signal families but not their weights: interactions (likes, shares, follows,
comments, content you create), video information (captions, sounds, hashtags), and device/account
settings, which "receive lower weight" ([D](https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you)).
Its one concrete example is completion: "a strong indicator of interest, such as whether a user
finishes watching a longer video from beginning to end, would receive greater weight than a weak
indicator, such as whether the video's viewer and creator are both in the same country" ([D](https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you)).

The transparency appendix adds detail: the system predicts likelihood to like, share, comment, or mark
"Not Interested"; follow the author or visit their profile; finish, skip, or favourite; "spend a
certain amount of time viewing"; and tap the soundtrack
([D](https://www.tiktok.com/safety/en/policies-and-engagement/recommendation-system)). Those are
*predictions*, not a published ranking order.

Ordered by strength, the best synthesis is Hootsuite's, explicitly practitioner inference on top of
TikTok's docs: strongest = watch time, completion, replays, shares; then comments, follows, saves;
then likes; weakest = device, language, location
([P](https://blog.hootsuite.com/tiktok-algorithm/)) — and TikTok has never confirmed a point system.

| Signal | What is actually documented |
|---|---|
| Watch time | Predicted "time spent viewing"; Creator Academy tells creators to raise "watch time" because "longer watch times signal compelling content" ([D](https://www.tiktok.com/creator-academy/en/article/guidelines-recommendation-system-intro)) |
| Completion | TikTok's own example of a *strong* signal ([D](https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you)); analytics exposes "finish rate" ([D](https://www.tiktok.com/creator-academy/en/article/decoding-tiktok-recommendation-system)) |
| Replays / shares / comments | All are predicted interactions; replay is not a separate documented field ([D](https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you)) |
| Saves / follows | "favorite a video" and "follow the video's author or interact with their profile" ([D](https://www.tiktok.com/safety/en/policies-and-engagement/recommendation-system)) |
| Negative feedback | "Not interested" limits that content type in the feed ([D](https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you)) |

Follower vs non-follower distribution: **no percentage is documented by TikTok.** What is documented
is that follower count and past hits "are [not] direct factors in the recommendation system"
([D](https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you)). Measurement agrees on
direction: Metricool's 2026 study of 2.31M posts puts the For You feed at "7 out of every 10 views"
([M](https://metricool.com/tiktok-study/)). Any specific non-follower share ("65–85% for mid-tier
creators") is an agency estimate, not TikTok.

## 2. Video length vs completion

The documented mechanism is total watch time: a long video watched to the end is TikTok's example of a
strong signal, and Creator Academy says "Well-crafted, long-form content thrives on the For You feed"
([D](https://www.tiktok.com/creator-academy/en/article/video-traffic-the-for-you-feed)).

Largest 2026 measurement: 8.0M brand videos (1K–1M followers), Jan–Jun 2026. Engagement peaks at
15–30 s (6.00%) and bottoms at 30–60 s (4.20%) before climbing to 5.90% above 180 s. Median views do
the opposite after 30 s: 1,000 at 15–30 s vs 11,136 at 120–180 s, an "11x"
([M](https://www.socialinsider.io/blog/how-long-are-tiktok-videos/)). The study attributes the split
to two scoring logics: short videos are easy to finish (engagement), long ones accumulate watch time
(reach) ([M](https://www.socialinsider.io/blog/how-long-are-tiktok-videos/)).

Both numbers are correlational across brands, and the long bucket is dominated by accounts that chose
to make long videos. No published A/B test, no TikTok statement that length is boosted. Defensible
2025–2026 claim: **length is not penalised if retention holds, and total watch time rewards length
only while completion stays acceptable** — a tradeoff to measure, not a platform rule.

## 3. The hook window

TikTok documents the three-second window as advice, not a threshold: "Hook viewers in the first three
seconds of your video to get them to stick around with techniques like asking questions, creating
suspense, using beautiful visuals"
([D](https://www.tiktok.com/creator-academy/en/article/video-traffic-the-for-you-feed)).

The only attached number comes from ad research, not organic: "over 63% of all videos with the highest
click-through rate highlight their key message or product within the first 3 seconds", with vertical
video getting "an average 25% higher 6-second watch-through rate" and 40% of top-VTR ads using text
overlays ([D, ad sample](https://ads.tiktok.com/business/en-US/blog/9-creative-tips-to-drive-auction-ad-performance)).
Those are 2020 ad creatives; do not quote them as organic benchmarks.

Hook mechanics are **not** documented. The taught model — open a loop the viewer needs closed,
interrupt the expected pattern, make visual + spoken + on-screen text agree so it works muted — is
practitioner inference ([P](https://blog.hootsuite.com/tiktok-algorithm/)), a hypothesis to test
against your own 1-second retention. "70% must survive 3 seconds" is folklore; no page states a
threshold.

## 4. Concrete limits

- Caption (video) via Content Posting API: **2,200 UTF-16 runes**, hashtags and mentions parsed
  ([D](https://developers.tiktok.com/docs/en/content-posting-api-reference-direct-post)).
- Photo post: title **90** UTF-16 runes, description **4,000**, up to **35** images
  ([D](https://developers.tiktok.com/docs/en/content-posting-api-reference-photo-post)).
- Duration: 3 min for all creators via API, 5 or 10 for some; **10 min** recorded in app; **60 min**
  uploaded ([D](https://developers.tiktok.com/docs/en/content-posting-api-media-transfer-guide),
  [D](https://www.tiktok.com/support/faq_detail?id=7581821547946580492)).
- Video file: **4 GB** max, MP4/WebM/MOV, H.264 recommended, 23–60 fps, 360–4096 px per side; images
  ≤1080p and ≤20 MB ([D](https://developers.tiktok.com/docs/en/content-posting-api-media-transfer-guide)).
- Bio: "Bios cannot exceed 80 characters"
  ([D](https://www.tiktok.com/support/faq_detail?id=7096681482017692162)); username 2–24 chars
  ([D](https://support.tiktok.com/en/getting-started/setting-up-your-profile/changing-your-username)).
- Hashtags: the app caps at **five**; reported by schedulers in Sep 2025 and confirmed indirectly by
  Buffer, which excluded six-plus posts because "TikTok's app has limited posts to five hashtags
  since mid-2025" ([M/P](https://www.planoly.com/blog/tiktok-5-hashtag-limit),
  [M](https://buffer.com/resources/tiktok-hashtags-data/)). No TikTok page states the cap.
- Text overlays: **no documented character limit.** Any number cited is a guess.
- Comments: **no TikTok help page found.** Third parties report 150 in app and 1,200 through the
  Business API comment endpoint ([P](https://bundle.social/tools/tiktok-character-counter)) — low
  confidence, verify in the composer.

In-app video captions are widely reported at 4,000 characters since 2023 while the API stays at 2,200;
one secondary source that checked says it "found no TikTok help page that states it"
([P](https://postboost.co/learn/tiktok-caption-character-limit)). Build to 2,200 (documented) and
treat 4,000 as an app-only convenience.

## 5. Cadence and timing

Cadence has the best evidence here. Buffer analysed 11.4M posts from 150K+ accounts with fixed-effects
regressions comparing each account to itself: 1 post/week → 2–5 gives up to **17%** more views per
post, 6–10 gives **29%**, 11+ gives **34%** — while median views stay flat (489 → 459) and p90 views
rise from 3,722 to 14,401 ([M](https://buffer.com/resources/how-often-should-you-post-on-tiktok/)).
Honest reading: more posting raises the ceiling by buying more tickets, not the floor. TikTok's own
advice agrees in kind — "Post more often!"
([D](https://www.tiktok.com/creator-academy/en/article/video-traffic-the-for-you-feed)).

Timing is **weak and contradictory.** Buffer (7.1M posts): Sunday 9 a.m., Saturday best day, evenings
6–11 p.m. ([M](https://buffer.com/resources/best-time-to-post-on-tiktok/)). Sprout: Tue–Thu 2–6 p.m.,
weekends worst ([M](https://sproutsocial.com/insights/best-times-to-post-on-tiktok/)). Buffer itself
notes the disagreement and points to your own Followers → Most active times panel. TikTok documents no
best time.

## 6. Sound and music

The Commercial Music Library holds 600,000+ pre-cleared tracks; Business Accounts see only that
library in the editor, and using the general library for brand content "risks copyright infringement"
([D](https://ads.tiktok.com/business/en-US/blog/audio-library-royalty-free-music)). The same page cites
Kantar: TikTok was the only platform where ads with audio produced significant lifts in both purchase
intent and brand favour.

Mechanically, commercial audio is a licensing constraint, not a reach signal; original audio is what
other users can attach to their own posts, which turns a sound into a distribution surface — "sounds"
are documented as both a video signal and a search object
([D](https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you)).

**"Trending sounds get more reach" is not evidenced.** No TikTok page quantifies a lift; the common
"47% more reach" figure traces to no study. TikTok documents the opposite pressure: a similarity check
means your feed "generally won't show two videos in a row made with the same sound", over-used sounds
being replaced for variety ([D](https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you)).
A trending sound gets you into a crowded pool, not out of it.

## 7. Search / SEO

TikTok documents Search as a separate surface with a different objective: "it values relevance over
video views and engagement"
([D](https://www.tiktok.com/creator-academy/en/article/driving-video-traffic-search)). Documented
inputs are **keywords in the video, subtitles, and captions**, plus clear titles and covers so "Search
[can] identify your theme" ([D](https://www.tiktok.com/creator-academy/en/article/driving-video-traffic-search)).
TikTok also warns that "irrelevant text stacking will actually negatively affect your video traffic"
([D](https://www.tiktok.com/creator-academy/en/article/driving-video-traffic-search)). Hashtags are
documented as a recommendation signal
([D](https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you)) and a search object
("videos, users, sounds, and hashtags")
([D](https://www.tiktok.com/creator-academy/en/article/driving-video-traffic-search)).

**Spoken words as an indexed field are inferred.** Hootsuite asserts the system processes voiceover and
on-screen text, hence auto-captions ([P](https://blog.hootsuite.com/tiktok-seo/)); TikTok's wording is
"subtitles", consistent with but not proof of speech transcription. Measured hashtag effect: 9.5M
posts, same-account comparison, hashtagged posts reached ~11% more people (range 9.6–13.2%), rising to
~18% at five tags, 64% of accounts gaining
([M](https://buffer.com/resources/tiktok-hashtags-data/)). That is a link, and Buffer says so.

## 8. What is not evidenced

- **A hard three-second cutoff / "initial test batch of 200–500 viewers".** No TikTok document
  describes a fixed test audience or a kill threshold; the system is a continuous prediction score,
  not a gate ([D](https://www.tiktok.com/safety/en/policies-and-engagement/recommendation-system)).
- **A point system** ("1 like = 1 point, 1 share = 5"). Never confirmed
  ([P](https://blog.hootsuite.com/tiktok-algorithm/)).
- **"#fyp / #foryou gets you onto the For You feed."** Never stated; hashtags are topic context and
  the feed is the default surface for everyone.
- **A best time to post.** No TikTok statement; the two largest 2026 studies contradict each other
  ([M](https://buffer.com/resources/best-time-to-post-on-tiktok/),
  [M](https://sproutsocial.com/insights/best-times-to-post-on-tiktok/)).
- **"Shadowbans."** No documented shadowban; what exists is For You feed ineligibility, which TikTok
  says it surfaces to creators
  ([P, checked against TikTok pages](https://joinveri.co/blog/tiktok-algorithm-myths/)).
- **Delete-and-repost to "reset" a video.** Duplicated content is explicitly not recommended
  ([D](https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you)).
- **A 4,000-character in-app caption.** No help page found; only the API's 2,200 and the photo post's
  4,000 are documented
  ([D](https://developers.tiktok.com/docs/en/content-posting-api-reference-direct-post)).
- **Completion benchmarks by length** ("80% under 15 s"). Invented tiers; Socialinsider publishes
  engagement and views by length, not completion
  ([M](https://www.socialinsider.io/blog/how-long-are-tiktok-videos/)).

## Numbers table

| Limit / behaviour | Value | Source | Confidence |
|---|---|---|---|
| Video caption (API) | 2,200 UTF-16 runes | [dev: Direct Post](https://developers.tiktok.com/docs/en/content-posting-api-reference-direct-post) | D — high |
| Video caption (in app) | 4,000 reported, undocumented | [postboost](https://postboost.co/learn/tiktok-caption-character-limit) | P — low |
| Photo post title | 90 UTF-16 runes | [dev: Photo](https://developers.tiktok.com/docs/en/content-posting-api-reference-photo-post) | D — high |
| Photo post description | 4,000 UTF-16 runes | [dev: Photo](https://developers.tiktok.com/docs/en/content-posting-api-reference-photo-post) | D — high |
| Photo carousel size | 35 images | [dev: Photo](https://developers.tiktok.com/docs/en/content-posting-api-reference-photo-post) | D — high |
| Image file | ≤1080p, ≤20 MB each | [dev: Media Transfer](https://developers.tiktok.com/docs/en/content-posting-api-media-transfer-guide) | D — high |
| Video, recorded in app | 10 minutes | [support: camera tools](https://www.tiktok.com/support/faq_detail?id=7581821547946580492) | D — high |
| Video, uploaded | 60 minutes | [support: camera tools](https://www.tiktok.com/support/faq_detail?id=7581821547946580492) | D — high |
| Video, API publish | 3 min all, 5–10 min some | [dev: Media Transfer](https://developers.tiktok.com/docs/en/content-posting-api-media-transfer-guide) | D — high |
| Video file size | 4 GB | [dev: Media Transfer](https://developers.tiktok.com/docs/en/content-posting-api-media-transfer-guide) | D — high |
| Frame rate / resolution | 23–60 fps, 360–4096 px | [dev: Media Transfer](https://developers.tiktok.com/docs/en/content-posting-api-media-transfer-guide) | D — high |
| Bio | 80 characters | [support: changing bio](https://www.tiktok.com/support/faq_detail?id=7096681482017692162) | D — high |
| Username | 2–24 chars, letters/digits/._ | [support: username](https://support.tiktok.com/en/getting-started/setting-up-your-profile/changing-your-username) | D — medium |
| Hashtags per post | 5 in app (since mid-2025) | [Planoly](https://www.planoly.com/blog/tiktok-5-hashtag-limit), [Buffer](https://buffer.com/resources/tiktok-hashtags-data/) | M — medium |
| Comment length | 150 in app / 1,200 Business API | [bundle.social](https://bundle.social/tools/tiktok-character-counter) | P — low |
| On-screen text | no documented cap | — | — |
| Best length, engagement | 6.00% ER at 15–30 s | [Socialinsider](https://www.socialinsider.io/blog/how-long-are-tiktok-videos/) | M — medium |
| Best length, views | 11,136 median at 120–180 s | [Socialinsider](https://www.socialinsider.io/blog/how-long-are-tiktok-videos/) | M — medium |
| Cadence lift | +17% views/post at 2–5/wk | [Buffer](https://buffer.com/resources/how-often-should-you-post-on-tiktok/) | M — medium |
| Hashtag reach lift | +11% (9.6–13.2%) | [Buffer](https://buffer.com/resources/tiktok-hashtags-data/) | M — medium |
| Hook message | 63% of top-CTR ads in first 3 s | [TikTok ads](https://ads.tiktok.com/business/en-US/blog/9-creative-tips-to-drive-auction-ad-performance) | D — ad-only |
| For You share of views | 7 of 10 | [Metricool](https://metricool.com/tiktok-study/) | M — medium |

## Confidence

**High.** Limits from developer docs and help-centre pages — caption, photo fields, carousel size,
durations, file size, bio — are machine-enforced and quoted verbatim. The existence of the ranking
*factors* is also high: TikTok's own wording across three properties.

**Medium.** Weight direction beyond completion, length performance, cadence, hashtag reach. Large
samples (2.3M–11.4M posts) with sane methods, but observational, brand-heavy, and published by vendors
selling analytics or scheduling. Reverse causation is live: good accounts post more, and long videos
come from accounts with a reason to make them.

**Low / inference only.** Hook mechanics, trending-sound value, spoken-word indexing, comment limits,
any non-follower percentage, and every retention "threshold". No TikTok document supports them; where a
number exists it is ad-sample or agency-claimed.

**What would change this:** a TikTok-published weight, a documented test-audience size, a controlled
length experiment, or an updated caption limit in the developer docs.

# Threads — evidence base

Meta's text-first app (July 2023) runs on the Instagram graph. Below: what Meta documents, what large datasets measure, and what is merely repeated. Values come only from text read on 2026-12-07.

## 1. How distribution works, as documented

*Following* is strict reverse-chronological over accounts you follow; *For You* is the ranked surface and the only one where discovery happens ([Meta Transparency Center](https://transparency.meta.com/features/explaining-ranking/ig-threads-feed/), 2025-03-07). Ranking has three documented steps — gather inventory (a *portion* of public content plus all content from accounts you follow), leverage signals, rank by predicted value — and the models "change frequently" ([same](https://transparency.meta.com/features/explaining-ranking/ig-threads-feed/)). Predictions are named: like, scroll-past, click, profile-tap, dwell, and *create a reply*; the reply model reads replies-to-replies engagement over the last hour and the viewer's own posting volume ([same](https://transparency.meta.com/features/explaining-ranking/ig-threads-feed/)). Instagram activity feeds it too — viewing an author's Instagram profile is a signal for follow and profile-tap predictions ([same](https://transparency.meta.com/features/explaining-ranking/ig-threads-feed/)).

Replies are first-class and measured. Meta: "replies account for almost half of the views on Threads"; "posts that drive conversations are more likely to get recommended" ([Meta Newsroom, 2024-10-21](https://about.fb.com/news/2024/10/find-your-community-with-new-threads-educational-insights/)). Buffer's fixed-effects model on 128,000 posts put author-replied posts ~42% above the same account's baseline — the largest of six platforms (LinkedIn +30%, Instagram +21%, Facebook +9%, X +8%, Bluesky +5%), two-thirds of profiles positive; correlation, not causation ([Buffer, 2026-02-24](https://buffer.com/resources/threads-comments-engagement/)).

Topic tags, not hashtags: one per post, 1–50 characters, spaces allowed, `#` optional ([Instagram Help](https://help.instagram.com/1356090605000312/)). Via the API only the first valid in-text tag counts and `.`/`&` are rejected ([Meta posts](https://developers.facebook.com/documentation/threads/posts.md)); extra `#words` are plain text.

Fediverse: opt-in, partial, beta. A public profile can enable ActivityPub sharing, after which fediverse users follow, view and interact ([Instagram Help](https://help.instagram.com/169559812696339/)). Meta calls it a beta "only … in certain areas", global except the European Region, claiming contact with "over 75% of all fediverse servers" ([Meta, 2025-06-17](https://about.fb.com/news/2025/06/its-now-easier-see-more-fediverse-content-threads/)). Deletion is best-effort — Threads "will ask" other servers, the post "may still be visible" ([Instagram Help](https://help.instagram.com/169559812696339/)). Mosseri: it "isn't driving a lot of Threads growth" ([Platformer, 2024-07-03](https://www.platformer.news/threads-175-million-users-adam-mosseri-interview/)).

### "Links are suppressed" — resolved

**False as stated, half-true in effect.** Mosseri, 2024-11-21: "We don't downrank links, but we don't place much value on p(click) and people don't like and comment on links much" ([post](https://www.threads.com/@mosseri/post/DCpQG0hz0m8)). Mosseri, 2025-06-03: "we've been working on making sure links are ranked properly. Links have been working much better for more than a month now" ([post](https://www.threads.com/@mosseri/post/DKdzO8fumTq)). The ranking explainer lists like, reply, click, tap and dwell predictions — no link-penalty feature ([Transparency Center](https://transparency.meta.com/features/explaining-ranking/ig-threads-feed/)).

What is real: link posts earn fewer interactions *per post*, because a click is neither like nor reply and interaction is what ranking consumes. Buffer puts pictures 37% above link posts on median engagement, links below video and above plain text ([Buffer stats](https://buffer.com/resources/threads-stats/), 2.5M+ posts). Meta capped posts at 5 unique links from 2025-12-22, failing with `THREADS_API__LINK_LIMIT_EXCEEDED` ([Meta posts](https://developers.facebook.com/documentation/threads/posts.md)). Operator rule: put the substance in the post, attach one link, expect link posts not to carry engagement — never "links are shadowbanned".

## 2. Concrete limits

Numbers exist only in Meta's API docs.
- **Post text: 500 characters, unchanged** — "500 characters per text post" ([overview](https://developers.facebook.com/documentation/threads/overview.md), [posts](https://developers.facebook.com/documentation/threads/posts.md)). The "10,000 limit" headline is wrong: 10,000 is a *long-form attachment* added 2025-09-04, not the body ([Meta Newsroom](https://about.fb.com/news/2025/09/attach-text-threads-posts-share-longer-perspectives/)).
- **Emoji count as UTF-8 bytes** against the 500 via the API; the in-app counter is its own ([posts](https://developers.facebook.com/documentation/threads/posts.md)) — API drafts need re-checking; one 4-byte emoji costs 4.
- **Text attachment:** 10,000 plaintext characters, text-only, not with a poll or second link ([text attachments](https://developers.facebook.com/documentation/threads/create-posts/text-attachments.md)).
- **Media per post:** a single post carries one image *or* one video (`media_type` is `TEXT`, `IMAGE` or `VIDEO`); more requires a carousel. **Carousel** 2–20 items, counts as one post; **video** 300 s, 1 GB, 23–60 fps, 1920 px, 9:16 recommended; **image** 8 MB, 10:1 ratio, 320 px min ([overview](https://developers.facebook.com/documentation/threads/overview.md), [posts](https://developers.facebook.com/documentation/threads/posts.md)).
- **Alt text** 1,000 characters ([publishing reference](https://developers.facebook.com/documentation/threads/reference/publishing.md)); **poll** 2–4 options × 1–25 chars, text-only, 24 h ([polls](https://developers.facebook.com/documentation/threads/create-posts/polls.md)); **GIF** one per post, blocks other media ([Instagram tips](https://about.instagram.com/blog/tips-and-tricks/instagram-threads-tips)).
- **Bio: no published Threads limit.** The circulating "150" is Instagram's bio limit ([Instagram Help](https://help.instagram.com/728994388226960/)), imported at signup; Threads' edit-profile page states no number ([Instagram Help](https://help.instagram.com/759628745637994/)).
- **Edit window** 15 minutes ([Instagram tips](https://about.instagram.com/blog/tips-and-tricks/instagram-threads-tips)).
- **API quotas, per profile, rolling 24 h:** 250 posts (carousel = 1), 1,000 replies, 100 deletions, 500 location searches; app calls = 4,800 × impressions (floored at 10), CPU caps 720,000 and 2,880,000 × impressions ([overview](https://developers.facebook.com/documentation/threads/overview.md)). Ceilings, not reach.

## 3. What actually grows an account in 2026

**Reply-first is the strongest evidenced lever.** Mosseri: "If you're really trying to grow your presence, you should reply much more than you post. And the sum of all your replies is about as valuable as the sum of all the value of all your posts" ([Platformer](https://www.platformer.news/threads-175-million-users-adam-mosseri-interview/)); the +42% own-comment figure is the measurement ([Buffer](https://buffer.com/resources/threads-comments-engagement/)), and Buffer reports the fastest-growing accounts "are incredibly active in the replies" ([Buffer](https://buffer.com/resources/how-to-grow-on-threads/)).

**Cadence: higher than other platforms, replies included.** Buffer: 3+ posts/day for faster growth, 2–3/day steady, ≥1/day to hold visibility — replies count ([Buffer](https://buffer.com/resources/how-to-grow-on-threads/)). Meta's 2024 line was softer: "at least 2–5 times per week" ([Meta Newsroom](https://about.fb.com/news/2024/10/find-your-community-with-new-threads-educational-insights/)). A platform minimum plus a vendor observation, not competing data.

**Cadence is not linear.** Buffer's 100,000+ user study: highly consistent posters (≥20 of 26 weeks, one post enough) at ~5× the median engagement per post of sporadic posters, plateauing near week 21 ([Buffer](https://buffer.com/resources/consistent-posting-study/)). Volume without quality dilutes — TikTok's ~22% frequency rise came with 19% less reach ([Metricool](https://metricool.com/how-often-businesses-post-social-media/)).

**Original posts.** Meta: "Top performing creators post original content specifically for Threads" ([Meta Newsroom](https://about.fb.com/news/2024/10/find-your-community-with-new-threads-educational-insights/)). Marketing-heavy brand content underperforms; pin promotions rather than broadcasting them ([Buffer](https://buffer.com/resources/how-to-grow-on-threads/)).

**Communities are the 2026 surface.** Shipped late 2025, out of beta at the 500M milestone, "one of the fastest-growing features", "growing more than fivefold"; Dec 2026 puts community suggestions in For You and Search, adds members-only replies and interest trends ([Meta 2025-10-02](https://about.fb.com/news/2025/10/introducing-threads-communities-find-your-people/), [2026-06-16](https://about.fb.com/news/2026/06/meta-launching-new-features-500-million-monthly-threads-users/), [2026-12-01](https://about.fb.com/news/2026/12/new-ways-to-find-start-and-join-communities-on-threads/)). No per-post lift published — a channel hypothesis to test.

**Cross-posting: direction matters.** Threads → Instagram is native: `crossreshare_to_ig` posts to a linked account *as a Story* ([publishing reference](https://developers.facebook.com/documentation/threads/reference/publishing.md)), matching the in-app share button ([Instagram tips](https://about.instagram.com/blog/tips-and-tricks/instagram-threads-tips)). Instagram → Threads auto-share exists as a share toggle in test and rollout ([MediaPost, 2024-05](https://www.mediapost.com/publications/article/395857/instagram-tests-cross-platform-posting-to-threads.html)). Threads imports the Instagram graph, so route existing audience in (Stories, bio badge) and grow inside Threads with replies ([Buffer](https://buffer.com/resources/how-to-grow-on-threads/)); cross-posted captions lose the one-tag semantics. **No evidence** supports Instagram cross-posts suppressing reach.

**Quote-posting:** `quote_post_id` and a `quotes` insight exist, so it is real and counted ([publishing reference](https://developers.facebook.com/documentation/threads/reference/publishing.md), [insights](https://developers.facebook.com/documentation/threads/insights.md)); no study read here isolates quote reach versus reply reach.

## 4. Format that performs

Media beats text on median engagement: pictures led, +0.6% over video, +37% over link posts, +60% over text; text-only still works because it is cheapest at the volume Threads rewards ([Buffer stats](https://buffer.com/resources/threads-stats/)). Meta: video, photo and carousel posts *containing text* average more views, and text+video combined helps ([Meta Newsroom](https://about.fb.com/news/2024/10/find-your-community-with-new-threads-educational-insights/)). Humor is the only attribute Meta quantified: "Funny content receives a higher number of views" ([same](https://about.fb.com/news/2024/10/find-your-community-with-new-threads-educational-insights/)).

Short text is the practitioner default, not a measured optimum. Hootsuite recommends under 200 characters against the 500 ceiling, reasoning that short posts invite replies — citing no dataset ([Hootsuite](https://blog.hootsuite.com/ideal-social-media-post-length/)). No study read here compares reach or reply rate by character count, and 10,000-character attachments (Sept 2025) have no published performance data. Line breaks and emoji: no evidence either way; emoji cost length (§2) with no documented engagement gain.

Timing: Buffer's 2.5M-post analysis peaks Thursday 09:00 local, weekday 06:00–11:00 strongest, Wednesday best day, evenings 18:00–23:00 and weekends weak — with its own caveat that "quality … will matter way more than whether you post at 9 a.m. or 10 a.m." ([Buffer, 2026-02-04](https://buffer.com/resources/the-best-time-to-post-on-threads/)).

## 5. Threads vs X vs Bluesky, for an operator

| | Threads | X | Bluesky |
|---|---|---|---|
| Scale | 500M MAU (Meta, 2026-06); 141.5M mobile DAU | ~550M users (SpaceX filing, 2026-03); 125M mobile DAU | ~40–43M total users (Sprout 2026) |
| Median engagement rate | 6.25% (Buffer, 10.2M posts, 2024) | 3.6% (same study) | not measured there |
| Median / mean engagements | 5 / 58, SD 628 | 4 / 328, SD 5,159 | 3 / 21, SD 279 |
| Distribution shape | steady, low variance | viral lottery | niche, flattest |
| Time spent | ~4 min/day | ~28 min/day | ~5m47s per visit |

Sources: [TechCrunch 2026-01-18](https://techcrunch.com/2026/01/18/threads-edges-out-x-in-daily-mobile-users-new-data-shows/), [Buffer 10.2M](https://buffer.com/resources/threads-vs-twitter/), [Buffer 1.7M](https://buffer.com/resources/x-threads-bluesky-data/), [Sprout 2026](https://sproutsocial.com/insights/new-social-media-demographics/), [Meta 500M](https://about.fb.com/news/2026/06/meta-launching-new-features-500-million-monthly-threads-users/), [X user count](https://finance.yahoo.com/media-advertising/articles/meta-threads-now-more-monthly-161328077.html).

- **Threads = compounding, low-variance text reach.** Median 5 engagements, SD 628: posts rarely explode, rarely die; X's SD 5,159 is the opposite trade ([Buffer](https://buffer.com/resources/x-threads-bluesky-data/)).
- **X = event spikes and web traffic** — ~145.4M daily web visits vs Threads' 8.5M (2026-01) ([TechCrunch](https://techcrunch.com/2026/01/18/threads-edges-out-x-in-daily-mobile-users-new-data-shows/)). Threads is a mobile story; don't budget it for referrals.
- **Bluesky = niche trust** at ~40M users, flattest distribution ([Buffer](https://buffer.com/resources/x-threads-bluesky-data/)).
- **Budget replies, not posts:** +42% on Threads, +8% on X, +5% on Bluesky ([Buffer](https://buffer.com/resources/threads-comments-engagement/)).
- **Ignore "Threads overtook X".** Said on the 2026-10-21 call with no number published; Meta's last figure is 500M MAU, and X still leads U.S. mobile and all web traffic ([24/7 Wall St.](https://finance.yahoo.com/media-advertising/articles/meta-threads-now-more-monthly-161328077.html)).
- **Headroom:** ~12% of marketers used Threads in 2026 while 45% planned to invest more ([Sprout](https://sproutsocial.com/insights/new-social-media-demographics/)) — a survey, not a measurement.

## 6. What is NOT evidenced

- **A link penalty.** No Meta document lists one; Mosseri denies downranking twice (§1).
- **An official best length.** No dataset compares reach or replies by character count; the 200-character line is unsourced advice.
- **Emoji, line-break, thread-length or per-topic timing effects** beyond Buffer's single timing study.
- **Quote-post reach.** Supported and counted, never isolated in a study read here.
- **A Threads bio limit.** No official number; 150 is inherited from Instagram.
- **A cross-post penalty from Instagram.** Widely repeated, no source, and Meta ships the feature.
- **Federation reach.** Opt-in, beta, excludes the EEA, drives no growth per Mosseri; no study measures impressions gained from fediverse followers.
- **Threads benchmarks from Socialinsider.** Its 2026 report covers TikTok, Instagram, Facebook and X only — 198M posts, 1.16M accounts ([Socialinsider](https://www.socialinsider.io/social-media-benchmarks)). Blog numbers labelled "Threads benchmarks" usually recycle Buffer or Metricool.
- **2023 early-adopter research generalising forward.** One study, July–September 2023 (1.25M accounts, 4.7M posts): Threads skewed political/AI where Instagram skewed lifestyle, median feedback under 1 like ([arXiv 2406.19277](https://arxiv.org/html/2406.19277v1)). Tone, not cadence.

## Numbers table

| Claim | Value | Source |
|---|---|---|
| Text post limit | 500 characters | [Meta overview](https://developers.facebook.com/documentation/threads/overview.md) |
| Emoji accounting (API) | UTF-8 bytes against 500 | [Meta posts](https://developers.facebook.com/documentation/threads/posts.md) |
| Text attachment | 10,000 characters | [Meta text attachments](https://developers.facebook.com/documentation/threads/create-posts/text-attachments.md) |
| Media per post | 1 image or 1 video; more = carousel | [Meta posts](https://developers.facebook.com/documentation/threads/posts.md) |
| Carousel | 2–20 items, counts as 1 post | [Meta overview](https://developers.facebook.com/documentation/threads/overview.md) |
| Video / image | 300 s, 1 GB / 8 MB, 10:1 | [Meta overview](https://developers.facebook.com/documentation/threads/overview.md) |
| Alt text | 1,000 characters | [Meta publishing reference](https://developers.facebook.com/documentation/threads/reference/publishing.md) |
| Poll | 2–4 options × 1–25 chars, 24 h | [Meta polls](https://developers.facebook.com/documentation/threads/create-posts/polls.md) |
| Topic tag | 1 per post, 1–50 chars | [Instagram Help](https://help.instagram.com/1356090605000312/) |
| Links per post | 5 unique max (2025-12-22) | [Meta posts](https://developers.facebook.com/documentation/threads/posts.md) |
| Edit window | 15 minutes | [Instagram tips](https://about.instagram.com/blog/tips-and-tricks/instagram-threads-tips) |
| API posts/replies/deletes/location | 250 / 1,000 / 100 / 500 per 24 h | [Meta overview](https://developers.facebook.com/documentation/threads/overview.md) |
| API call budget | 4,800 × impressions per 24 h | [Meta overview](https://developers.facebook.com/documentation/threads/overview.md) |
| Reply-to-own-comments lift | +42% (128k posts) | [Buffer](https://buffer.com/resources/threads-comments-engagement/) |
| Median engagement rate vs X | 6.25% vs 3.6% (10.2M posts) | [Buffer](https://buffer.com/resources/threads-vs-twitter/) |
| Median / mean engagements | 5 / 58 (X: 4 / 328) | [Buffer](https://buffer.com/resources/x-threads-bluesky-data/) |
| Picture vs text vs link | +60% vs text, +37% vs link | [Buffer stats](https://buffer.com/resources/threads-stats/) |
| Best time | Thu 09:00 local; weekday 06–11 | [Buffer](https://buffer.com/resources/the-best-time-to-post-on-threads/) |
| Cadence | 3+/day fast, ≥1/day floor; Meta 2–5/week | [Buffer](https://buffer.com/resources/how-to-grow-on-threads/), [Meta](https://about.fb.com/news/2024/10/find-your-community-with-new-threads-educational-insights/) |
| Consistency effect | ~5× engagement at 20+ of 26 weeks | [Buffer](https://buffer.com/resources/consistent-posting-study/) |
| Impressions / interactions per post | 1,536 / ~25 (39.7M posts) | [Metricool 2026](https://metricool.com/press-release-2026-social-media-study/) |
| Monthly active users | 500M (2026-06); 400M (2025-08) | [Meta](https://about.fb.com/news/2026/06/meta-launching-new-features-500-million-monthly-threads-users/), [TechCrunch](https://techcrunch.com/2025/08/12/threads-now-has-more-than-400-million-monthly-active-users/) |
| Mobile DAU vs X | 141.5M vs 125M (2026-01) | [TechCrunch](https://techcrunch.com/2026/01/18/threads-edges-out-x-in-daily-mobile-users-new-data-shows/) |
| Daily web visits vs X | 8.5M vs 145.4M (2026-01) | [TechCrunch](https://techcrunch.com/2026/01/18/threads-edges-out-x-in-daily-mobile-users-new-data-shows/) |

## Confidence

**High — platform-documented.** Character, media, carousel, video, alt-text, poll, topic-tag and link limits; API quotas and the call formula; the 15-minute edit window; For You versus Following; ActivityPub opt-in and its beta/regional scoping; insight definitions — `views` and `shares` are flagged "in development" and `clicks` exists only at user level ([insights](https://developers.facebook.com/documentation/threads/insights.md)). Checked against the docs, not summaries.

**Medium — large datasets with stated method.** Buffer's 10.2M-post engagement comparison, 1.7M-post distribution comparison, 128k-post reply regression (fixed effects plus Z-score cross-check), 2.5M-post timing study, and Metricool's 39.7M-post 2026 study. All are self-selected customers of a scheduling tool; medians mix formats; Buffer warns Threads and X may compute engagement differently ([Buffer](https://buffer.com/resources/threads-vs-twitter/)). Directionally reliable, not a guaranteed per-post outcome.

**Low / unverified.** The ~5× consistency effect is cross-platform, not Threads-specific. Meta's "almost half of views are replies" has no published dataset. 500M MAU and the 2026 "overtook X" claim are unaudited; Similarweb DAUs are estimates disagreeing with Meta's counting, so scale numbers should not be compared across sources.

**Explicitly unresolved.** Whether the in-app counter and the API byte rule agree at 500; whether long-form attachments beat 500-character posts; whether quote posts beat replies; and the real ranking weight of a link click. Each needs Meta documentation or a controlled 4-week A/B read through the Insights API (`views`, `likes`, `replies`, `reposts`, `quotes`).

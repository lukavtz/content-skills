# Metrics by format

What each platform actually shows, under the name it shows it, and whether the metric leads or
lags. Nothing here is a benchmark: no value, no threshold, no target. A rate is only read against
the account's own baseline for the same format and length band
(`../../docs/research/growth-loops.md#6-measurement-discipline`).

Two rules hold the table:

- **A metric the panel does not show is not a metric.** If a platform exposes no completion, the
  diagnosis uses the metrics it does expose and picks the tree node that those can split.
- **Derived rates are marked.** "Per 1,000 views" and "per reach" are divisions the operator
  performs on two exposed numbers; they are not panel fields, and the division must be stated so
  the next read repeats it.

## TikTok

Source: `../../docs/research/tiktok.md#1-ranking-signals` for the documented signals and the
analytics field names; `#2-video-length-vs-completion` for the length split.

| Name as exposed | What it counts | Denominator | Leads or lags |
|---|---|---|---|
| Views | plays; the panel's own count | — | context only |
| Watch time / "time spent viewing" | seconds held per view | per view | **leads** |
| Finish rate | share reaching the end, relative to length | views | **leads** |
| Likes | taps | views | context only |
| Comments | replies | views | leads weakly (text posts only) |
| Shares | sends | views | lags follow by hours, leads follows by days |
| Favourites (saves) | keeps | views | lags the leading pair, leads follows |
| Profile visits | taps into the profile from the post | views | lags stay, leads follows |
| New followers | follows attributed to the post | views | lags |
| "Not Interested" | negative feedback | views | diagnostic only |
| Traffic source split | For You / following / search / profile / sound | views | **intake field**, not a verdict |

Not exposed, so not used: a replay count (replays are a predicted interaction in TikTok's own
documentation, "not a separate documented field"), and any completion threshold. Completion
benchmarks by length are invented tiers (`../../docs/research/tiktok.md#8-what-is-not-evidenced`).

## YouTube

Sources: `../../docs/research/youtube.md#1-how-youtube-says-recommendations-work` for the two key
metrics cards; `#2-shorts-mechanics` for views, engaged views and "Stayed to watch"; `#4-retention-
mechanics` for the 30-second intro and the processing lag.

### Long-form

| Name as exposed | What it counts | Denominator | Leads or lags |
|---|---|---|---|
| Impressions | times a thumbnail was shown | — | context only |
| Impressions click-through rate | clicks ÷ impressions | impressions | **leads** |
| Views | plays past the platform's view definition | — | context only |
| Average view duration | mean seconds watched | views | **leads** |
| Average percentage viewed | mean share of runtime | views | **leads** |
| Intro retention ("after the first 30 seconds") | share still watching at 0:30 | views | **leads** |
| Retention curve, spikes and dips | share watching at each second | views | diagnostic only |
| Subscribers gained | subscriptions attributed to the video | views | lags |
| Returning viewers | viewers who had watched before | viewers | lags |
| Traffic source split | browse / search / suggested / external | views | intake field |

### Shorts

| Name as exposed | What it counts | Denominator | Leads or lags |
|---|---|---|---|
| Views | starts, including replays; no minimum watch time | — | context only |
| Engaged views | stayed past the initial seconds, loops excluded | views | **leads** |
| "Stayed to watch" | share who did not swipe away | views | **leads** |
| Likes | taps | views | context only |
| Subscribers | subscriptions attributed to the Short | views | lags |

Not exposed on the Shorts card: impressions and CTR — the Shorts card shows "views, likes, and
subscribers" (`../../docs/research/youtube.md#1-how-youtube-says-recommendations-work`). A Shorts
diagnosis therefore runs on "Stayed to watch" and engaged views, never on CTR.

Not exposed anywhere: a session-level watch-time total, and any swipe-away threshold
(`../../docs/research/youtube.md#7-what-is-not-evidenced`).

## Threads

Source: `../../docs/research/threads.md#1-how-distribution-works-as-documented` for the ranking
predictions and `#6-what-is-not-evidenced` plus the numbers table for the insight fields. The
Insights API exposes `views`, `likes`, `replies`, `reposts`, `quotes`; `views` and `shares` are
flagged "in development" and `clicks` exists only at user level.

| Name as exposed | What it counts | Denominator | Leads or lags |
|---|---|---|---|
| Views | appearances in the ranked feed | — | context only |
| Likes | taps | views | context only |
| Replies | replies to the post | views | **leads** |
| Reposts | shares of the post | views | **leads** |
| Quotes | quote-posts of the post | views | leads weakly |
| Shares | sends (field in development) | views | leads |
| Clicks | link clicks, user level only | views | diagnostic only |
| Follows | follows attributed to the post | views | lags |

Replies are the platform's own first-class unit — Meta states replies "account for almost half of
the views" — so replies per view is the text post's leading metric, not likes. Likes are context:
the ranking model consumes like, reply, click, tap and dwell predictions, and a like is the
cheapest of them (`../../docs/research/threads.md#1-how-distribution-works-as-documented`).

Not exposed: an official best length, a link penalty, and quote-post reach isolated from reply
reach (`../../docs/research/threads.md#6-what-is-not-evidenced`).

## Telegram

Source: `../../docs/research/telegram.md#1-what-mechanically-drives-reach-inside-telegram` for the
view counter's definition and forwards; the numbers table for the statistics gating.

| Name as exposed | What it counts | Denominator | Leads or lags |
|---|---|---|---|
| Post views | views of the post **including forwarded copies**; a returning reader is counted again after ~4 days | subscribers | **leads** |
| Views over time | the post's view graph | — | intake field |
| Forwards | copies a public channel forwarded, visible in post statistics | views | **leads** |
| Reactions | emoji taps | views | context only |
| Subscribers | subscribers gained in the window | — | lags |
| Feed views / feed-sourced subscribers | For You versus Added, split from December 2026 | views | intake field, practitioner-sourced |
| Reach as share of subscribers | derived: views ÷ subscriber base | subscriber count | **leads**, if stated as a division |
| ERR | derived: post reach ÷ subscribers, a Russian-market convention | subscribers | lags |

Two hard limits on a Telegram diagnosis. The counter is not unique readers — forwards are
included and returning readers are re-counted, so "views" cannot be read as people. And advanced
statistics are gated server-side, so a channel below the threshold has only the post counter:
that channel's diagnosis runs on views per subscriber and forwards, and its first experiment may
be "grow the base until the panel opens".

Not exposed: completion, watch time, dwell, and any per-post retention. Telegram has no video
retention metric, so the tree's completion branch (N2) is unavailable for this format and the
diagnosis starts at N1 or N4.

## Cross-format intake table

One row per post, filled at the read. Columns are the panel's names, not re-derived ones.

| Field | TikTok | YouTube long | YouTube Shorts | Threads | Telegram |
|---|---|---|---|---|---|
| reached | Views | Impressions | Views | Views | Post views |
| held | Finish rate + watch time | Avg. view duration + intro retention | Stayed to watch + engaged views | Replies ÷ views | Forwards ÷ views |
| kept | Favourites | — | — | Reposts, quotes | — |
| carried | Shares | — | Likes | Shares | Forwards |
| account | New followers | Subscribers gained | Subscribers | Follows | Subscribers |
| source | For You / following / search | browse / search / suggested | Shorts feed / search | For You / Following | feed / Added / forwards |

A blank cell is a fact about the platform, not a missing measurement. Do not fill it by inference.

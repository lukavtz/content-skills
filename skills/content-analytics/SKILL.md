---
name: content-analytics
description: >-
  Turns a number the operator reports into a ranked set of causes, each with the metric that
  would confirm it and the one experiment that separates them. Run when views, completion,
  follows or saves moved and two explanations fit equally well; when one post beat or missed its
  neighbours and the next one must repeat or avoid it; or when a closed week needs its one
  variable for next week. Not for choosing what to publish next (that is `content-operator`) and
  not for fixing the asset (that is `hook-engine`, `retention-script` or the platform playbook).
license: MIT
metadata:
  version: 0.1.0
  platforms: [telegram, tiktok, youtube, threads]
  updated: 2026-12-07
---

# Content analytics

A number is not a diagnosis; it is a discriminator. Every report — "reach fell", "completion is 34%", "900 views and two follows" — is compatible with several causes at once, and the plausible ones usually imply opposite fixes. The job is to cut the set: name the causes the number still allows, find the one metric on which they disagree, and design the single experiment that makes them disagree in public. A dashboard reports. A diagnosis excludes. "Engagement is up" excludes nothing, so it is not an answer to give an operator.

Two consequences set the shape of this skill. A content change can only be judged on a metric the change can move inside one asset — the leading metric of its own format (`../../docs/research/growth-loops.md#6-measurement-discipline`); the account-level metric arrives later and is confounded by cadence, audience mix and time. And one asset is not a sample: it differs from its baseline in topic, day and audience at once, so it can suggest a hypothesis but never confirm one (same section).

## When this fires

- Numbers came back and two explanations fit equally well.
- One post beat or missed its neighbours and the next one has to repeat or avoid it.
- The operator wants to change the hook, the length, the cadence or the format, and cannot name the metric that would prove it worked.
- A week is closing and stage 7 owes the next week one variable.
- Someone reports "engagement is up" as if it were a finding.

Not for choosing what to publish next — that is `content-operator`, stage 2. Not for editing the asset — the fix belongs to `hook-engine`, `retention-script`, or the platform playbook. This skill selects the cause and the test; it does not write the post.

## The intake

Seven fields before any diagnosis. A missing field is itself the first finding: the answer is "insufficient data", and the first experiment is the one that produces the missing field.

| Field | Ask for | Why the diagnosis fails without it |
|---|---|---|
| Asset | link, exact revision, format, length | a rate without its denominator compares to nothing |
| Age | hours since publish, and whether the platform has finished processing | retention "typically takes 1–2 days to process" and key moments need ≥60 s and ≥100 views (`growth-loops.md#6-measurement-discipline`) |
| Platform numbers | the labels and values exactly as the panel shows them, never a re-derived rate | "views" is a different event on each platform (`references/metrics-by-format.md`) |
| Distribution source | following / feed / search / forwards, where the platform splits it | the same reach number means "the feed refused it" or "the followers did not open it" — opposite fixes |
| Expectation | what the operator expected, in one number, and why | with no prior there is no surprise to explain, and no null for the experiment |
| Baseline | same format and length band, the account's own recent posts, same measurement window | cross-account and cross-platform figures are the counting trap (`growth-loops.md#1-attention-economics`) |
| What changed | the last content or cadence change and its date | otherwise an old change is attributed to a new post |

**Machine-readable intake.** When the account has a JSON export, run
`python tools/read_week.py --metrics week.json --baseline baseline.json` first. It validates the
export against `data/metrics.schema.json`, joins every row to the queue entry's `asset_id`, sorts by
`published_at`, and prints one flag per asset: `TOO_YOUNG` (<48 h), `LOW_SAMPLE` (<100 views),
`NO_BASELINE` (no same-format baseline for the account) or `READY`. It stops at the gates; it never
names a cause. `--json` returns the same intake for an agent. Without an export, fill the seven
fields from the panel by hand and mark what is missing.

**Stop at day one.** Under 48 hours and under 100 views the reading is the sample, not the content: retention is still processing, and Shorts are "continuously resurfaced … over days or even weeks", so the first hours sample subscribers rather than distribution (`growth-loops.md#6-measurement-discipline`). Return the asset to the queue and say when to read it.

If the operator brings one asset and no baseline, the answer is not a cause. It is the experiment that builds one: n≥2 posts of the same format and length band, recorded, before any verdict.

## The diagnosis tree

Start from the symptom the operator names, not from the metric that looks worst. Each split is one question the platform's own numbers can answer. Each leaf is one cause, the metric that kills its counter-hypothesis, and the experiment that settles it; `references/diagnosis-tree.md` carries every node with its full protocol.

**Reach below the format's baseline**

1. Is the leading metric at or above baseline? Yes → the content held, the distribution did not: go to 1a. No → the content lost the stop: go to *Completion below baseline*.
1a. Is the follower share of views above its own baseline? Yes → the post never left the follower set (surface). *Counter:* the audience shrank. *Discriminator:* subscriber delta over the same window. *Experiment:* keyword-bearing title and first line on the same payload, 2 posts against 2 controls; metric, search or browse share, then views.
1b. No → wrong audience. *Counter:* a cadence drop hit every post. *Discriminator:* the other posts of the same week. *Experiment:* the same payload re-addressed to the named segment, 2 against 2; metric, stay rate at 48 h.

**Completion below the format's baseline**

2. Read the shape, not the number: monotone decline is the null and only a change in slope carries information (`growth-loops.md#3-retention-structure`).
2a. Cliff in the first 3 s, or the first 10% of runtime → weak hook. *Counter:* that is this length band's normal shape. *Discriminator:* the same-length baseline curve. *Experiment:* rewrite first frame and first spoken clause to name the payoff, 2 against 2; metric, stay rate.
2b. Cliff at the first answer, after the promise was made → promise mismatch, or the payoff arrives late. *Counter:* weak hook, i.e. the viewer left before the promise could be judged. *Discriminator:* where the cliff sits relative to the promise. *Experiment:* hold the body, change the packaging to match it — native title/thumbnail A/B where offered; metric, CTR and intro retention.
2c. Flat opening, one steep mid dip, recovery → pacing, density collapsed. *Counter:* the dip is just length. *Discriminator:* the same-length baseline curve; a step, not a slope. *Experiment:* cut or compress that segment, same payload, 2 against 2; metric, completion and the curve at the cut.
2d. Gradual decline, almost no completion → no payoff; the loop never closes. *Counter:* the payoff exists but is late. *Discriminator:* does the curve rise at the answer? *Experiment:* move the answer to halfway, 2 against 2; metric, completion.

**High completion, low follows**

3. Are profile visits low? Yes → nothing to continue: no reason to follow. *Counter:* the topic is not follow-worthy. *Discriminator:* profile visits — nobody looked versus looked and declined. *Experiment:* explicit next-episode promise plus a series frame on 2 posts against 2 standalone; metric, follows per 1,000 views at one week.
3a. No → the profile does not pay off what the post promised. *Counter:* the format's follow rate is simply low. *Discriminator:* the format's own follows-per-1,000 baseline. *Experiment:* rewrite bio and pinned post to the series' promise, content held fixed, two weeks; metric, profile visits to follows.

**High views, low saves**

4. Are sends, forwards or reposts also low? Yes → private value; nothing to keep or pass on. *Counter:* this format never saves. *Discriminator:* the format's own save baseline. *Experiment:* add one reusable artefact — checklist, rule, table — to the same claim, 2 against 2; metric, saves per reach.
4a. No → passable but not keepable: the payload is a story where the surface rewards a reference. *Counter:* the artefact existed and was buried. *Discriminator:* whether the reusable part appears before the halfway point. *Experiment:* the same payload rebuilt as a saveable post, 2 against 2; metric, saves per reach.

**A good post, then a bad one**

5. Did the second post change the topic cluster? Yes → wrong audience; go to 1b with the second post's numbers. No → 6.
6. Did it change the format or the length band? Yes → the leading metric changed with the format, so the two are not comparable; re-read each against its own baseline before calling it a regression. No → 7.
7. Is it younger than 48 h or under 100 views? Yes → a day-one read, not a result: hold, re-read at 48 h. No → 8.
8. Did every format fall since a date? Yes → account-level event, not content. *Counter:* the topic. *Discriminator:* posts before and after the date with no content change. *Experiment:* restore the prior format for 2 posts; metric, reach against the pre-date baseline.
8a. No → the good post was the outlier. *Counter:* its variable is a lever. *Discriminator:* whether the lift repeats. *Experiment:* replicate its one distinguishing variable on 2 more posts, 2 controls; metric, the format's leading metric. If it does not repeat, the first post was the tail, not the cause (`growth-loops.md#5-cadence-and-compounding`).

## Leading vs lagging

| Format | Leading — judge at 48 h+ | Lagging — judge weekly |
|---|---|---|
| Short video | stay rate or 3-second hold, completion | follows per 1,000 views, profile visits |
| Long video | intro retention (first 30 s), CTR where impressions exist | subscribers per 1,000 views, returning viewers |
| Text post | replies per reach, reposts, saves | follows, DM sends |
| Channel post | views per post against subscriber base, forwards | subscriber growth, notification-enabled share |

Source: `growth-loops.md#6-measurement-discipline`. Four rules follow.

- **A content change is judged on the leading metric of its own format.** A hook is judged on stay rate, packaging on CTR, body on intro retention and completion. Judging a hook on follows measures the audience, not the hook.
- **Leading metrics have a denominator inside the asset**, so one asset can move them; lagging metrics aggregate over assets and need a week. That is why a single post can support a hypothesis about the hook and never about growth.
- **Changing the format changes the metric.** The new format's leading metric is not comparable with the old one's; compare each with its own baseline (`references/metrics-by-format.md`).
- **Never compare across platforms.** "Views" counts different events, and per-reach rates exist to stop raw counts being read as a dashboard (`growth-loops.md#1-attention-economics`).

## The experiment protocol

1. **Write the variable as a diff.** "Opening names the payoff" against "opening sets up the question" — not "better hooks". One variable per test, whatever else changes is a confound.
2. **Keep a control in rotation.** The current best variant stays in the schedule; the treatment is the same format, same length band, same slot (`growth-loops.md#6-measurement-discipline`).
3. **State the prior before the run**, in the account's own units: expected direction, expected size, and the result that would disconfirm it. The prior is the null the read tests, and the only defence against a story fitted after the fact.
4. **Fix the metric before the run.** Repeated checks inflate false positives; switching metrics mid-run is worse (Johari et al. 2017, cited in the same section).
5. **n≥2 per arm, and enough volume for the metric to move.** n≥2 is the floor, not the target: the arithmetic in that section puts about 1,200 views per arm at 80% power to separate 30% from 35% completion. A format that cannot reach the volume gets "no verdict", recorded as such — not a smaller claim.
6. **Declare the stop rule**: posts per arm, minimum views per post, and a date. No interim stop on a good-looking number.
7. **Use native A/B where offered.** YouTube Test & Compare runs three titles or thumbnails on one video — the one case where packaging can be isolated with the body as its control.
8. **Refuse one-asset verdicts.** A single asset has no control: it differs from the baseline in topic, day and audience at once. The native A/B is the sole exception, because the platform randomises one element and holds the rest.

## The weekly read

Fifteen minutes on a closed week, once.

| Minutes | Do | Output |
|---|---|---|
| 0–3 | fill the intake row for every post: date, format, length, views at 48 h+, leading metric, lagging metric, source split | the week's table |
| 3–7 | convert to the account's units: follows and forwards per 1,000 views, leading rate per format | comparable numbers, no cross-platform ones |
| 7–11 | rank deviations against the same-format baseline, take the largest, walk the tree from that symptom | one symptom, one leaf |
| 11–15 | write the diagnosis in the `content-operator` week schema, and copy the experiment's arms into next week's candidates | one variable for next week |

Ignore, deliberately: anything under 48 h and 100 views; likes as a verdict; absolute counts without a denominator; one post's swing while the format median is flat — the distribution is heavy-tailed and one post is one draw (`growth-loops.md#5-cadence-and-compounding`); cross-platform and cross-account comparisons; day-of-week experiments, because no platform publishes a best time and the large TikTok studies contradict each other (`tiktok.md#5-cadence-and-timing`, `youtube.md#7-what-is-not-evidenced`); and an algorithm-change story until every format in the same window shows the same drop.

## Worked example

The operator reports: "Tuesday's TikTok got 640 views against our 1,800 median — was the hook bad?" Intake first: age 50 h, so the gate passes; baseline is the last 12 posts in the same length band; expectation was 1,800 and two saves; finish rate is 31% against the format's 29% baseline.

The leading metric is at baseline, so the content held: the tree starts at the reach symptom, not the hook. Source split: followers are 61% of views against a 38% baseline. The discriminator is the rest of the week — all four posts are down 35–55% with their leading metrics intact. That kills the audience leaf; the account-level leaf is the one still standing.

Diagnosis: reach fell across formats and topics in one window while every leading metric held, so the mechanism is outside the asset. One variable: the surface. Experiment: same payload with a keyword-bearing title and first line, 2 posts against 2 controls in the prior slot; metric, search share then views; stop rule, 2 per arm, the operator's 1,000-view floor per post, or 7 days. The hook is not touched — there is no evidence against it, and changing it would have destroyed the one thing still working.

## Failure modes

| Symptom | Cause | Fix |
|---|---|---|
| Every number arrives with a story attached | diagnosis by narrative, not by discriminator | name the counter-hypothesis and the metric that kills it before accepting a cause |
| The diagnosis lists four causes of equal weight | no discriminating metric was found | a leaf without a discriminator is not a leaf; go up one node |
| A verdict on one post | n=1, no control | run to n≥2 per arm or record "no verdict" |
| The metric changed mid-week | peeking | fix the metric before the run; a new metric starts a new run |
| Two arms differ in topic and day | confounded | one variable, one slot, same length band |
| A vendor benchmark inside the diagnosis | cross-account figure used as baseline | use the account's own format baseline; the pack publishes none |
| "Engagement is up" | a dashboard sentence | name the metric, its denominator, and the causes it is still compatible with |
| Everything is down, the asset got rewritten | account-level event blamed on content | test whether all formats fell in the same window first |

## References

- `references/diagnosis-tree.md` — open when walking a symptom to a leaf: every node, signature, counter-hypothesis, experiment and stop rule.
- `references/metrics-by-format.md` — open at intake and at the read: each platform's own metric names, their denominators, and which are leading.

# Diagnosis tree

The literal tree. Every branch is authored, every leaf ends in an experiment, and no leaf says
"investigate further". Walk it once per symptom; do not apply every node to one post.

## How a node is written

Each node carries: the question that splits it, the metric signature that answers the question,
the cause it selects, the counter-hypothesis it must beat, the discriminator (which metric, read
in which comparison), and the experiment. A leaf has no outgoing question — only an experiment.

Thresholds are never numbers from this file. Every rate is compared with the account's own
baseline for the same format and length band; where a floor is needed, the operator sets it as a
prior and records it (`../../docs/research/growth-loops.md#6-measurement-discipline`).

Two gates run before the tree:

- **Gate A — age.** Under 48 h or under 100 views: no verdict. Retention "typically takes 1–2 days
  to process"; Shorts resurface "over days or even weeks" (same section).
- **Gate B — baseline.** No same-format, same-length-band baseline in the same measurement window:
  no cause. The first experiment builds the baseline. n≥2 posts of the format, recorded, before
  any read.

## Root — pick the symptom, not the worst metric

| Symptom the operator names | Enter at |
|---|---|
| reach below the format's baseline | N1 |
| completion below the format's baseline | N2 |
| high completion, low follows | N3 |
| high views, low saves | N4 |
| one good post, then a bad one | N5 |

If the operator names two symptoms, take the one the format's leading metric reports. A short
video's leading metric is stay rate or 3-second hold; a long video's is intro retention and CTR; a
text post's is replies per reach; a channel post's is views per post against the subscriber base
(`../../docs/research/growth-loops.md#6-measurement-discipline`).

### Leaves are the taxonomy, one to one

Every leaf names one row of the failure taxonomy of `../../docs/research/growth-loops.md#7-failure-taxonomy`,
or the one account-level event the taxonomy deliberately omits. A leaf that names any other cause is
not a leaf — the cause is unsupported, so the node above it is the real answer. The eight taxonomy
rows exhaust the supported set; there is no ninth, and the two extra leaves are an absence of cause,
not a new one.

| Leaf | Cause | Taxonomy row |
|---|---|---|
| N2a | weak hook — no reason to stop | 1 |
| N2b | promise mismatch — hook sells a different video | 2 |
| N1a-i | surface — eligible for followers only (the taxonomy's "wrong feed", distribution half) | 3 |
| N1b | wrong audience — right content, wrong cluster | 3 |
| N4b | wrong format — passable but not keepable | 4 |
| N2d | no payoff — loop never closes | 5 |
| N2c | bad pacing — density collapses mid-piece | 6 |
| N3a | no reason to follow — one-off, no throughline | 7 |
| N3b | profile does not pay off the promise (the taxonomy's row 7, account half) | 7 |
| N4a | no reason to share — private value | 8 |
| N8a | account-level event — outside the asset, outside the taxonomy | — |
| N8b | no cause: the lift was the tail | — |

Rows 3 and 7 split into two leaves each, because the taxonomy's metric signature names two
different mechanisms per row — a delivery problem and a segment problem for 3, a missing series
and a mismatched profile for 7. The split is the discriminator doing its job, not new causes.

Nodes N6 and N7 are not leaves: N6 refuses a comparison that does not exist and sends the operator
to two same-format reads, N7 is Gate A and sends them to a scheduled re-read. Neither may be
reported as a diagnosis.

---

## N1 — Reach below baseline

**Question.** Is the format's leading metric at or above its baseline?

**Signature.** Views (or impressions, or post views) down; stay rate / completion / replies per
reach flat or up.

**Split.** Yes → N1a. No → N2. Reach is downstream of the stop and the stay; a leading metric
below baseline makes the reach number a consequence, not a separate finding.

### N1a — reach down, leading metric held

**Question.** Is the follower share of views above its own baseline?

**Signature.** The panel's source split shows followers taking a larger slice than usual while
total reach fell.

**Yes → N1a-i: the post never left the follower set (surface).**
- *Likely cause.* Distribution surface: the post was eligible for followers only — search and
  browse did not pick it up (TikTok: For You vs following; YouTube: Shorts feed / search / browse /
  external; Threads: For You vs Following; Telegram: the 2026 feed's For You / Added split).
- *Counter-hypothesis.* The audience itself shrank, so the same share is a smaller number.
- *Discriminator.* Subscriber delta over the same window, read against the same window one week
  earlier. Falling subscribers explain a falling follower slice; flat subscribers do not.
- *Experiment.* Keyword-bearing title and first line over the same payload, 2 posts against 2
  controls in the prior slot. One variable: the searchable phrasing. Metric: search or browse share
  first, then views at 48 h+. Stop rule: 2 per arm, the operator's view floor per post, or 7 days.
- *Fails when.* The topic is unsearchable (a reaction, a moment). Then the surface is the feed and
  the node is N1b.

**No → N1b: wrong audience.**
- *Likely cause.* The content is fine for whoever watched it, and the right people were not in the
  delivery pool: good completion among viewers, flat median, rare spikes, comments from the wrong
  segment (`growth-loops.md#7-failure-taxonomy`, row 3).
- *Counter-hypothesis.* A cadence drop hit every post in the week, so this post is a sample of a
  smaller pool, not a misfire.
- *Discriminator.* The other posts of the same week at the same age. If all of them fell with
  leading metrics intact, the tree goes to N7; if only this cluster fell, the audience moved.
- *Experiment.* The same payload re-addressed to the named segment — the language bank's own words
  in the first line and title, same length and slot — 2 posts against 2 controls. Metric: stay rate
  at 48 h+, then reach. Stop rule: 2 per arm or 7 days.
- *Fails when.* The segment cannot be named from real comments. Then the experiment is
  `audience-research`, not a post.

---

## N2 — Completion below baseline

**Question.** What shape does the curve have? Read the shape, not the percentage: a monotone
decline is the null hypothesis, and only a change in slope carries information
(`growth-loops.md#3-retention-structure`).

**Signature.** Completion down against the same-length baseline; the curve's inflections locate
the seam.

**Split.** N2a / N2b / N2c / N2d by where the curve leaves its baseline shape. If two shapes
appear, fix the earlier one: a video cannot be diagnosed as both a weak hook and a promise
mismatch from one curve (`growth-loops.md#7-failure-taxonomy`).

### N2a — cliff in the first 3 s, or the first 10% of runtime

- *Likely cause.* Weak hook: no reason to stop (`growth-loops.md#7-failure-taxonomy`, row 1).
- *Counter-hypothesis.* This length band's normal shape is a front-loaded drop, and nothing was
  lost beyond it — short-form abandonment is front-loaded as a base rate.
- *Discriminator.* The same-length baseline curve, aligned by percentage of runtime. A baseline
  that also cliffs at the same place means the post is normal; a baseline that holds means the
  opening is the variable.
- *Experiment.* Rewrite the first frame and the first spoken clause to name the payoff, body and
  length untouched, 2 posts against 2 controls. Metric: stay rate or 3-second hold. Stop rule:
  2 per arm, fixed reading date, no interim stop.
- *Fails when.* The opening already names the payoff. Then the seam is N2b.

### N2b — cliff at the first answer

- *Likely cause.* Promise mismatch: the hook sold a different video, or the payoff arrived after
  the viewer's reason to stay expired (`growth-loops.md#7-failure-taxonomy`, row 2).
- *Counter-hypothesis.* Weak hook: the viewer left before the promise could even be judged. The
  discriminator is where the cliff sits, not that one exists.
- *Discriminator.* The seam's position relative to the promise. A drop before the promise is
  delivered is N2a; a drop after it is delivered — and before the next debt opens — is here.
- *Experiment.* Hold the body fixed and change the packaging to match it: native title/thumbnail
  A/B where the platform offers it (YouTube Test & Compare runs three titles or thumbnails on one
  video), otherwise 2 re-titled posts against 2 controls. Metric: CTR where impressions exist,
  intro retention otherwise. Stop rule: the platform's own A/B resolution, or 2 per arm.
- *Fails when.* The body does not pay the promise at all. Then the fix is the script and the
  experiment is `retention-script`'s beat sheet, tested on the next post.

### N2c — flat opening, one steep mid dip, recovery

- *Likely cause.* Pacing: value density collapsed mid-piece (`growth-loops.md#7-failure-taxonomy`,
  row 6).
- *Counter-hypothesis.* The dip is the length: every post of this runtime sags at the same absolute
  second.
- *Discriminator.* The same-length baseline curve, and slope versus step. A step at one boundary is
  a beat; a slope over many seconds is accumulation
  (`../../skills/retention-script/SKILL.md`, seam inventory).
- *Experiment.* Cut or compress that segment, same payload and same opening, 2 against 2. Metric:
  completion, and the curve at the cut. Stop rule: 2 per arm; the cut is the only variable.
- *Fails when.* The dip is where a required step sits (a legal line, a setup). Then it is a
  format constraint and the experiment is length, not that segment.

### N2d — gradual decline, almost no completion

- *Likely cause.* No payoff: the loop never closes (`growth-loops.md#7-failure-taxonomy`, row 5).
- *Counter-hypothesis.* The payoff exists but lands late, so the curve rises when it arrives.
- *Discriminator.* Does the curve rise at the answer? A rise means late; no rise means absent.
- *Experiment.* Move the answer to the halfway point and cut setup, 2 against 2. Metric:
  completion. Stop rule: 2 per arm, same length band, one read.
- *Fails when.* There is no answer in the material. Then the idea has no payoff and the experiment
  is a different angle, not a different edit.

---

## N3 — High completion, low follows

**Question.** Are profile visits low against the format's own baseline?

**Signature.** Completion at or above baseline; follows per 1,000 views below; profile visits
either low or normal.

**Yes → N3a: nothing to continue.**
- *Likely cause.* No reason to follow: the post is a one-off with no throughline
  (`growth-loops.md#7-failure-taxonomy`, row 7).
- *Counter-hypothesis.* The topic is not follow-worthy: nobody follows an account for this subject,
  so the post did its job and the account is the wrong container.
- *Discriminator.* Profile visits. Low visits means nobody looked; normal visits with low follows
  means they looked and declined — and that is N3b, not this node.
- *Experiment.* An explicit next-episode promise plus a recognisable series frame on 2 posts
  against 2 standalone posts. Metric: follows per 1,000 views at one week. Stop rule: 2 per arm,
  two weeks, no read before the second arm closes.
- *Fails when.* The account has no repeatable format to promise. Then the experiment is
  `content-operator`'s stage 2 — choose a series, not an episode.

**No → N3b: the profile does not pay off the promise.**
- *Likely cause.* They looked and declined: bio and pinned post describe a different account than
  the post that earned the visit.
- *Counter-hypothesis.* The format's follow rate is simply low, and this is normal for it.
- *Discriminator.* The format's own follows-per-1,000 baseline. At baseline, this is not a fault;
  below it, the profile is.
- *Experiment.* Rewrite bio and pinned post to the promise the winning posts make; content held
  fixed for two weeks. Metric: profile visits to follows. Stop rule: two weeks, no content change
  in the window.
- *Fails when.* Profile visits are already falling. Then it is N3a and the profile is not the
  bottleneck.

---

## N4 — High views, low saves

**Question.** Are sends, forwards or reposts also below baseline?

**Yes → N4a: private value.**
- *Likely cause.* No reason to share: decent completion, weak saves and sends, comments say
  "useful" and nobody forwards (`growth-loops.md#7-failure-taxonomy`, row 8).
- *Counter-hypothesis.* This format never saves: it is entertainment, and saves are the wrong
  metric for it.
- *Discriminator.* The format's own save baseline. At or above baseline, this is not a fault.
- *Experiment.* Add one reusable artefact — checklist, rule, table, template — to the same claim,
  2 against 2. Metric: saves per reach. Stop rule: 2 per arm, one read at 48 h+.
- *Fails when.* The claim cannot be made reusable without becoming a different post. Then the
  payload belongs to a saveable format, and the experiment is `repurpose-matrix`.

**No → N4b: passable but not keepable.**
- *Likely cause.* The payload is a story where the surface rewards a reference: it travels as a
  send, but nothing in it is worth returning to.
- *Counter-hypothesis.* The reusable part existed and was buried past the halfway point, so
  nobody who left early saw it.
- *Discriminator.* Where the reusable element appears relative to the median exit. Before it, the
  problem is placement; after it, the problem is the payload.
- *Experiment.* The same payload rebuilt as a saveable post — the artefact first, the story as
  support — 2 against 2. Metric: saves per reach. Stop rule: 2 per arm.
- *Fails when.* Saves are not the goal for this account. Then record the goal and stop; a metric
  nobody is optimizing is not a symptom.

---

## N5 — One good post, then a bad one

**Question.** Did the second post change the topic cluster?

**Yes → N1b**, with the second post's numbers as the symptom. A topic change is an audience
change; re-running N1b is cheaper than a new node.

**No → N6.** Continue.

### N6 — did it change the format or the length band?

**Yes → no comparison exists.** The leading metric changed with the format, so the two posts are
not comparable; re-read each against its own baseline
(`../../docs/research/growth-loops.md#1-attention-economics` — a view is not a view across
formats or platforms). The pair is not an experiment; each format's next pair is.
- *Experiment.* Two posts in each format, against two controls of that same format — never one
  format against the other. Metric: each format's own leading metric. Stop rule: n≥2 per format
  before either number is compared with anything.

**No → N7.**

### N7 — is it younger than 48 h or under 100 views?

This is **Gate A repeated at the leaf**, not a leaf. A tree that ends here has not diagnosed
anything, and the output is a scheduled re-read, not a finding: hold, re-read at 48 h and at
100+ views (`../../docs/research/growth-loops.md#6-measurement-discipline`).

**Yes → stop, schedule the re-read.** The diagnosis is owed at the re-read, not now.

**No → N8.**

### N8 — did every format fall since a date?

**Yes → N8a: account-level event.**
- *Likely cause.* Something outside the asset: a surface change, a distribution change, a cadence
  drop, a platform-wide shift. Every format in the window fell with its leading metric intact.
- *Counter-hypothesis.* The topic got worse, and every format happened to be on that topic.
- *Discriminator.* Posts before and after the date with no content change, in two different
  formats. Same drop in two formats kills the topic explanation.
- *Experiment.* Restore the prior format exactly — same length band, same opening type, same slot
  — for 2 posts. Metric: reach against the pre-date baseline. Stop rule: 2 posts; if reach does
  not recover, the change is outside the operator's control and the read closes as "no verdict".
- *Fails when.* The drop is one format only. Then it is that format's baseline, and N2 or N3
  applies.

**No → N8b: the good post was the outlier.**
- *Likely cause.* The lift was the tail, not a lever: the distribution is heavy-tailed, and one
  post popping is a draw, not a cause (`growth-loops.md#5-cadence-and-compounding`).
- *Counter-hypothesis.* Its one distinguishing variable is a lever and will repeat.
- *Discriminator.* Whether the lift repeats. One repeat is suggestive; n≥2 with a control arm is
  the smallest read that can carry a decision.
- *Experiment.* Replicate the good post's single most distinctive variable on 2 more posts against
  2 controls, everything else held. Metric: the format's leading metric. Stop rule: 2 per arm. If
  it does not repeat, record the first post as variance and do not change the format.
- *Fails when.* The variable cannot be isolated — the good post differed in topic, hook, length and
  day at once. Then the experiment is a fresh pair built to isolate one of them.

---

## Leaf checklist

Before a leaf is accepted as the diagnosis:

- The cause is one row of the failure taxonomy, or one account-level event — never two with equal
  weight.
- The counter-hypothesis is written down, in the operator's words.
- The discriminator names a metric and the comparison it is read against.
- The experiment changes one variable, has n≥2 per arm and a control, fixes the metric before the
  run, and declares a stop rule.
- No number in the leaf is a benchmark from outside the account. Priors are the operator's and are
  labelled as priors.

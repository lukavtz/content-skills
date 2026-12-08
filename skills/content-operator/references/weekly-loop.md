# Weekly loop — checklist, criteria, artifact schema

Disclosed from `skills/content-operator/SKILL.md`. Open this when running a week, when a stage's
output looks finished but the next stage cannot start, or when the operator asks what "done" means
for a stage.

The loop is fixed in order. Each stage is a gate: it passes only when both its completion criteria
and its artifact schema hold. A stage that passes its criteria and fails its schema is not done —
the next stage has nothing typed to consume.

## Stage 1 — Research

Owner: `audience-research` (audience side), `trend-radar` (timeliness side).

Checklist:

1. State what the week is trying to change: one variable, written as a sentence.
2. Collect the audience side: who watches, the pains that repeat, and the verbatim lines already
   said in public. Do not paraphrase a verbatim.
3. Collect the timeliness side: for each candidate format, sound or topic, a trend card with a
   go/no-go and the window in which entering still makes sense.
4. Hand every candidate idea both sides or mark which side is missing.

Completion criteria:

- Every candidate idea cites at least one verbatim line or one live trend card.
- Every trend card carries a go/no-go; "maybe" is not a decision.
- The week's variable from step 1 is named in the brief.

Artifact — the brief file itself plus three week-level fields. The brief's own field set is
canonical (`skills/audience-research/references/audience-brief-template.md`); do not restate it here,
so the two cannot drift.

```yaml
week: <YYYY-Www>
variable: <the one thing this week tests>
brief_path: <path to the filled audience brief>
candidate_ideas:
  - idea: <one line>
    evidence: <brief pain/quote ID, or trend card id>
```

Fails when: a "verbatim" is a paraphrase, an idea has no evidence, the variable is absent, or
`brief_path` points at a file missing the brief's required fields.

## Stage 2 — Angle

Owner: the operator. No skill in this pack scores angles; the decision is made against the brief.

Checklist:

1. Take the candidate ideas that survived stage 1.
2. For each, write the angle in one sentence and the evidence line it rests on.
3. Choose exactly one. Write down what the other two would have tested, so the choice is visible.
4. Hand the chosen angle, its evidence, and the discarded alternatives to stage 3.

Completion criteria:

- Exactly one angle is chosen.
- The evidence line quotes the brief or the trend card rather than summarising it.
- The discarded alternatives are recorded with the reason they lost.

Artifact:

```yaml
chosen_angle:
  angle: <one sentence>
  evidence: <quoted verbatim or trend card id>
  promise: <what the viewer gets if they stay>
  discarded:
    - angle: <one sentence>
      why_not: <reason>
```

Fails when: two angles are still open, the evidence is a summary, or no promise is written.

## Stage 3 — Hook and script

Owner: `hook-engine`, then `retention-script`.

Checklist:

1. Extract the hook from the chosen angle's strongest element — not from a template.
2. Write the hook block in three layers: spoken line, on-screen text, opening visual. They must
   differ; muted-first viewing decides.
3. Build the beat sheet on top of the hook: each beat labelled with the promise it closes.
4. Set the retention targets the beat sheet must meet, and mark the beat most likely to lose the
   viewer.

Completion criteria:

- The hook's spoken and on-screen text are not the same words.
- Every beat sheet beat names which hook promise it pays off.
- The beat most at risk of a drop is named, with the beat that rescues it.

Artifact:

```yaml
hook_block:
  spoken: <line>
  on_screen: <line>
  visual: <what is in frame one>
  promise: <the one thing the body owes the viewer>
  extracted_from: <the angle element it came from>
beat_sheet:
  - name: <canonical beat name — debt, stake, proof, re-hook, payoff, landing …>
    start: <m:ss>
    end: <m:ss>
    loop: <opens|holds|closes> <which debt>
    retention_target: <HOLD|CONCEDE|RECOVER>
    on_screen: <what the eye gets at the beat's first second>
    seam: <S1..S6 or none>
    pays_off: <hook promise>
  riskiest_beat: <beat name>
  rescue: <beat name>
```

The six beat fields are `retention-script`'s, not this file's — that skill owns the canonical sheet
and `tiktok-playbook`/`youtube-playbook` consume its names verbatim. Copy them, do not rename them.

Fails when: the hook could be swapped onto any topic, the beat sheet does not reference the hook, the
riskiest beat is unnamed, or a beat name is not one the canonical sheet defines.

## Stage 4 — Adapt

Owner: `repurpose-matrix`, then the platform skill for each target.

Checklist:

1. Decide the target platforms from the brief, not from habit.
2. For each target, the matrix says what stays, what is rebuilt, and what is dropped.
3. The platform skill turns the plan into a native asset.
4. Check the assets against each other: no two are the same file with a different caption.

Completion criteria:

- Every target platform has an asset.
- Each asset names what was rebuilt for its platform.
- No asset is a verbatim copy of another platform's asset.

Artifact:

```yaml
adaptation_plan:
  - platform: <telegram|tiktok|youtube|threads>
    asset: <path or inline draft ref>
    stays: [<element>]
    rebuilt: [<element>]
    dropped: [<element>]
```

Fails when: an asset carries no rebuilt element, a target platform is missing, or two assets are
identical.

## Stage 5 — Check

Owner: `platform-specs` (hard limits), `brand-voice` (measured voice rules).

Checklist:

1. Run the limit check on every asset. Every failure quotes the offending span and the limit's key.
2. Run the voice report on every asset. Every failure quotes the rule and the span.
3. If a check fails, fix the asset and re-run that check only — not the whole week.
4. If a check fails twice on the same asset, stop and re-read the angle: the execution may be right
   and the angle unworkable.

Completion criteria:

- Both reports are present for every asset.
- Every failure is either fixed and re-run, or escalated to stage 2 with the reason.
- A limit never loses to a voice rule: a platform fact is not negotiable.

Artifact:

```yaml
limit_report:
  - platform: <platform>
    asset: <ref>
    status: <pass|fail>
    failures: [{key: <limit key>, span: <quoted>}]
voice_report:
  - asset: <ref>
    status: <pass|fail>
    failures: [{rule: <rule name>, span: <quoted>}]
```

Fails when: a report is missing, a failure has no span, or a limit was overridden by a voice rule.

## Stage 6 — Approve

Owner: `publishing-ops`.

Checklist:

1. Present the asset, both stage 5 reports, and the schedule to a named human.
2. The human approves, edits, or rejects. The pack never approves on its own authority.
3. Record the approver's `account_id` and `permalink`, the `channel`, the verbatim `words`, and the
   exact `revision` that was approved.
4. An edit after approval returns the asset to stage 5 before it re-enters the queue.

Completion criteria:

- `approvals` carries a named human: account, permalink, channel, words, and time.
- `approvals.revision` equals `revision`; the entry is not schedulable otherwise.
- Nothing enters the queue without that approval.

Artifact — the canonical field set (`data/queue-entry.schema.json`; full example in
`skills/publishing-ops/references/queue-entry.md`):

```yaml
asset_id: <platform-YYYYMMDD-slug>
platform: <telegram|tiktok|youtube|threads>
format: <format key under that platform in data/platform-specs.json>
revision: <hex, >=8 chars>
final_text: <string>
media: [{ref: <path>, alt: <string or NONE>}]
scheduled_for: <string>
approvals: {account_id: <string>, permalink: <string>, channel: <string>,
            words: <string>, at: <string>, revision: <must equal revision>}
checks:
  limits: [{key: <string>, exit: <0|1|2>, ran_at: <string>}]   # a list, so multi-cap assets work
  voice: {status: <pass|fail|manual>, ran_at: <string>}
rollback: <string>
```

`revision` is the operator's hash of `final_text` plus media refs, at least 8 hex characters; the
tool never computes it. `approvals.revision` must equal `revision`, so an edit invalidates the yes.

`format` must be a key under `platform` in `data/platform-specs.json`; `checks.limits` is a list,
one record per cap checked, and each `key` must resolve through `tools.specs.limit`. Validate the
entry with `python tools/check_queue.py --entry entry.yaml` (0 valid, 1 invalid, 2 unreadable).

Fails when: `approvals` is blank, `format` is not defined for the platform, `checks.limits` is
empty or a key does not resolve, `rollback` or a media `ref` is blank, or an edited asset kept its
old approval.

## Stage 7 — Measure

Owner: `content-analytics`.

Checklist:

1. Read the week that has closed, not the week in progress. Name the week.
2. Compare against the same measurement window as the baseline, not an arbitrary slice.
3. Diagnose: name the one variable that moved and the mechanism that would explain it.
4. Turn the diagnosis into one experiment for the next stage 1 — one variable, one week.

Completion criteria:

- The diagnosis names one variable and one mechanism.
- The comparison window matches the baseline's.
- Next week's candidate ideas carry the experiment.

Artifact:

```yaml
diagnosis:
  week: <YYYY-Www>
  variable: <the stage 1 variable>
  observed: <what moved>
  mechanism: <why it would move>
  confidence: <documented|inferred>
  next_experiment:
    variable: <one variable>
    hypothesis: <sentence>
```

Fails when: the diagnosis lists several causes with equal weight, the window differs from the
baseline, or the next experiment changes two variables.

## Loop-level rules

- A stage can be re-entered. A check failure at stage 5 goes to stage 4 or 3, never forward. A
  failure caused by the angle goes to stage 2 — never forward.
- One variable per week. If two change, attribution is lost and the diagnosis is a guess.
- Measurement reads a closed week. Friday's assets are not Sunday's data.
- Neither limits nor approvals are compressible. Time may be cut in stages 2 through 4; not 5 or 6.
- What this pack does not do: publishing automatically, handling credentials, scraping private data,
  or producing engagement that did not happen.

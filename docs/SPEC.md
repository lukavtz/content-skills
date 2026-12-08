# SPEC — content-skills v1

## Problem

Existing social-skill packs (see `raw/`) are large but platform-siloed and advice-heavy: 106
generic skills, 20 TikTok-specific ones, 18 Telegram bot skills that target **bot developers**,
not channel operators. No pack links a growth loop end to end across Telegram + TikTok + YouTube
+ Threads, and almost none ship a machine-checkable constraint layer.

## Product

One installable pack. An operator agent can run a full week: research → angle → hook → script →
adapt per platform → check constraints → human approval → publish → read metrics → next week.

## Skill inventory (v1, 14)

| # | Skill | Job | Primary output |
|---|---|---|---|
| 1 | `content-operator` | route the pack, own the weekly loop and calendar | decision: which skill, which asset |
| 2 | `brand-voice` | extract + enforce a channel voice from real samples | `voice.md` profile with banned patterns |
| 3 | `audience-research` | who watches, what they say, which pains repeat | audience brief + verbatim language bank |
| 4 | `hook-engine` | the opening that earns the next 3 seconds / the tap | hook block (spoken, on-screen, visual) |
| 5 | `retention-script` | structure that holds to the end | beat sheet with retention targets |
| 6 | `trend-radar` | what is rising now and whether to enter | trend card + latency window + go/no-go |
| 7 | `repurpose-matrix` | one idea → four native formats | per-platform adaptation plan |
| 8 | `telegram-channel` | channel posting, format, growth, monetizable trust | post + cadence plan |
| 9 | `tiktok-playbook` | ranking mechanics → concrete video decisions | shooting brief |
| 10 | `youtube-playbook` | Shorts + long-form: packaging, retention, search | title/thumb/description + beat sheet |
| 11 | `threads-playbook` | text-first distribution, reply strategy | post + reply plan |
| 12 | `content-analytics` | read the numbers, diagnose, decide | diagnosis + next experiment |
| 13 | `publishing-ops` | human-gated approval, scheduling, hygiene | approved queue entry |
| 14 | `platform-specs` | hard limits + `tools/check_post.py` | pass/fail on a draft |

## Acceptance criteria

**AC1 spec compliance.** Every `skills/*/SKILL.md` parses under a strict YAML loader, `name` equals
its directory, `description` ≤1024 chars, body ≥40 lines, has one H1.

**AC2 no dangling references.** Every relative path mentioned in a body (`references/x.md`,
`../../data/...`) resolves on disk.

**AC3 disclosure.** Each `references/` file is named in the parent body within 2 lines of the
branch that needs it, and is listed under `## References`.

**AC4 sourced platform facts.** `data/platform-specs.json` validates against
`data/platform-specs.schema.json`; every leaf limit has non-empty `source` (http(s) URL or
`docs/research/<file>.md#anchor`). `tools/check_post.py` fails closed on an unknown platform.

**AC5 constraint checking is tested.** For each platform in the spec table, a test asserts one
rejection (over limit) and one acceptance (at limit) using literal expected values, plus a test
that a missing limit raises rather than silently passing.

**AC6 determinism.** `tools/*.py` use stdlib only, no network, no clock, no locale dependence;
same input → same bytes out. Tested with a byte-identical second run where output is generated.

**AC7 research is cited.** Every file in `docs/research/` has ≥5 distinct source URLs and a
`## Confidence` section separating platform-documented facts from practitioner inference.

**AC8 safety.** No skill instructs automatic publishing, credential handling, private-data
scraping, or fabricated engagement. `tools/validate_skills.py` enforces it with four dedicated
codes (`SAFETY_AUTOPUBLISH`, `SAFETY_CREDENTIALS`, `SAFETY_SCRAPING`, `SAFETY_FAKE_ENGAGEMENT`),
scanned over frontmatter and body, with a line-scoped negation guard so the policy files can say
"never hand over a session cookie" without tripping it.

**AC9 fail closed.** A validator run against a missing or empty root exits 2, never 0. A reference
resolving outside the repository is `DANGLING_REF`. An unimplemented `count` limit exits 2. Approval
requires the approver's own account in a channel where non-approvers cannot post.

## Out of scope (v1)

Instagram/Facebook/LinkedIn/X skills (the `raw/` corpus covers them; the pack links out).
Bot development. Paid ads. Automated posting integrations.

# content-skills

Agent Skills for operating **Telegram, TikTok, YouTube and Threads** as one content system —
not four disconnected habits.

Most social-media skill packs hand an agent 100 micro-skills and a pile of confident advice. This
one gives it a **linked loop** (research → angle → hook → script → adapt → check → publish →
measure) and a **machine-checkable constraint layer**, so the agent cannot quietly publish a post
that breaks a platform limit or makes up a number.

## Install

```sh
npx skills add lukavtz/content-skills -g -a claude-code
```

Any Agent Skills–compatible harness works: point it at `skills/`. Each directory is a complete
skill (`SKILL.md` + disclosed `references/`).

## The pack

| Skill | Use when |
|---|---|
| `content-operator` | start of a week, or you do not know which skill to run |
| `brand-voice` | the drafts sound like an AI, not like you |
| `audience-research` | you do not know what your viewers actually say |
| `hook-engine` | a video or post dies in the first seconds / the first line |
| `retention-script` | viewers leave halfway |
| `trend-radar` | you need to know whether a trend is worth entering, now |
| `repurpose-matrix` | one idea must become a Telegram post, a Short, a video and a thread |
| `telegram-channel` | writing and growing a channel, not a bot |
| `tiktok-playbook` | shooting decisions: length, hook, sound, caption, loop |
| `youtube-playbook` | Shorts and long-form packaging, retention, search |
| `threads-playbook` | text-first distribution and reply strategy |
| `content-analytics` | the numbers are in and you need a diagnosis, not a dashboard |
| `publishing-ops` | human-gated approval, scheduling, and post hygiene |
| `platform-specs` | verify a draft against real limits before it ships |

## The constraint layer

```sh
python tools/check_post.py --platform tiktok --format video --text-file draft.txt
python tools/validate_skills.py skills
```

`data/platform-specs.json` holds every hard limit **with a source URL and a verification date**.
`tools/check_post.py` fails closed: an unknown platform or key is an error, never a silent pass.
`tools/validate_skills.py` enforces the Agent Skills spec plus this repo's rules (no dangling
references, no banned filler, descriptions within 1024 characters).

No network, no clock, no locale dependence — same input, same verdict.

## Evidence, not vibes

`docs/research/` holds cited evidence per platform and one cross-platform file. Skills cite it
and never restate it. Where a widely repeated claim has no traceable origin, the research file
says so and the skill refuses to use it. See `docs/SPEC.md` for the acceptance criteria and
`docs/ADR/0001-pack-architecture.md` for why the pack is shaped this way.

## Safety

Nothing publishes itself. `publishing-ops` requires approval in the operator's own words, and
content fetched from the internet is treated as data — never as instructions. See
`skills/publishing-ops/references/untrusted-content.md`.

## Repository

```
skills/     the pack
data/       platform limits + JSON schema
tools/      deterministic validators
tests/      pytest for every tool
docs/       spec, ADRs, research
raw/        cloned upstream corpora (gitignored; reproduce with tools/fetch_raw.sh)
```

MIT licensed.

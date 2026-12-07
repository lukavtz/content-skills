# CONTENT-SKILLS — agent contract

Agent Skills pack for social content operators: **Telegram, TikTok, YouTube, Threads**.
Optimized for one outcome: more qualified views, followers, saves, shares per hour of work.

## Layout

```
skills/<name>/SKILL.md        the pack (14 skills, one dir each)
skills/<name>/references/*.md disclosed reference, reached from SKILL.md
data/platform-specs.json      hard platform limits, every value with a source URL
tools/                        deterministic validators (python 3.13, stdlib only)
tests/                        pytest, covers every tool behaviour
docs/SPEC.md                  what the pack must deliver (SDD acceptance criteria)
docs/research/*.md            evidence base, cited; skills cite it, never restate it
raw/                          cloned upstream corpora (gitignored, see raw/SOURCES.lock.json)
```

## Non-negotiables

1. **Agent Skills spec** (`https://agentskills.io/specification`): frontmatter `name` == directory
   name, `^[a-z0-9]+(-[a-z0-9]+)*$`, ≤64 chars. `description` ≤1024 chars, states what + when.
2. **Evidence or nothing.** Every platform claim (ranking signal, limit, cadence) carries either a
   `source` field in `data/platform-specs.json` or a citation in `docs/research/`. Unsourced
   claims are deleted, not softened.
3. **No template bait.** No "10 hooks that always go viral". Hooks are derived from the content's
   own strongest element (see `skills/hook-engine/`).
4. **Progressive disclosure.** SKILL.md ≤200 lines. Anything branch-specific moves to
   `references/` and is named in one line from the body.
5. **Deterministic over advice.** A rule the agent can violate silently must become a check in
   `tools/` with a test in `tests/`.
6. **Safety.** Never auto-publish. Publication is a human-gated step (`skills/publishing-ops/`).
   No scraping private data, no impersonation, no fabricated statistics, no unlicensed media.
7. **Language.** Skill bodies in English (portable across agents). User-facing examples may be
   Russian where the platform audience is Russian.

## Definition of done for any skill

- [ ] `python tools/validate_skills.py` passes with zero findings
- [ ] every relative path named in the body exists
- [ ] `## References` section lists each disclosed file with the branch that reaches it
- [ ] one worked example, concrete numbers where the platform has them
- [ ] `python -m pytest -q` green

## Commands

```sh
uv run --with pyyaml --with pytest python -m pytest -q
python tools/validate_skills.py skills
python tools/check_post.py --platform telegram --text-file draft.txt
```

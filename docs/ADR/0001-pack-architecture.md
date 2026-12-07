# ADR 0001 — one linked pack, platform facts in data, checks in tools

**Status:** accepted 2026-12-07

## Context

`raw/` holds 9 upstream packs (190 SKILL.md files). Three shapes exist:

- **Breadth packs** (`social-media-skills/skills`, 106 skills): strong cross-platform coverage,
  1 skill per micro-task, heavy inter-skill referencing, no executable layer.
- **Platform packs** (`sergebulaev/tiktok-skills`, `linkedin-skills`): best-in-class frontmatter
  discipline, `references/` split (voice rules, algorithm heuristics, untrusted-content policy),
  Python validators, eval harness. This is the quality bar.
- **Bot packs** (`Aztech-1729/telegram-skills`): 21 skills for bot *developers*. Zero overlap with
  channel *operators*. Named `telegram-` but useless for growth.

Reuse verdict: copy the **structural discipline** of the sergebulaev packs (frontmatter validator,
references split, approval gate, untrusted-content rule), not their prose. Do not vendor code —
their libs depend on Apify/Publora/Pixfaro SaaS credentials we do not have.

## Decision

1. **14 skills in one pack**, cut by *decision the operator must make*, not by platform feature.
   Micro-skills ("caption-writer", "hashtag-strategy") are merged into the skill that owns the
   output, because a separate skill per artefact multiplies dispatch errors without adding
   knowledge.
2. **Platform limits live in `data/platform-specs.json`, not in prose.** Prose limits rot silently;
   a JSON record with a `source` URL can be re-verified and diffed.
3. **`tools/check_post.py` is the contract between writing and publishing.** It is deliberately
   dumb: table lookup, no model calls.
4. **`raw/` is gitignored, pinned by `raw/SOURCES.lock.json`.** Committing 34MB of third-party
   MIT/unknown-licensed repos into our history is unreviewable and license-risky; the lockfile
   plus `tools/fetch_raw.sh` reproduces the exact corpus.

## Consequences

- Updating a platform limit = one JSON edit + one test edit. No prose hunting.
- The pack cannot drift into "advice that sounds right": unsourced numbers fail AC4.
- Fewer, deeper skills mean a wrong route costs more — mitigated by `content-operator` owning the
  router table and by each skill's description carrying its own triggers.
- If a platform changes ranking mechanics, only the matching `docs/research/` file and the
  platform skill need editing; the foundation skills stay put.

## Rejected alternatives

- **Vendoring all 190 upstream skills** — duplicates, contradictions, 4 different house styles,
  and no single owner. Install cost > value.
- **One skill per platform feature (106-skill shape)** — dispatch ambiguity; agents pick the
  wrong micro-skill and produce a fragment.
- **All-in-one 2000-line mega skill** — context load every turn, no progressive disclosure.

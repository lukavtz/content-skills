# Limit maintenance and the limits of the gate

Two procedures live here because a run of the checker never reaches them: extending the data file,
and knowing which quality questions the checker cannot answer. The skill body sits near the repo's
line ceiling, so material for a single branch belongs in this file, not in `SKILL.md`.

## Adding a limit

The data file is the only place a number may live. Adding one is a seven-step edit; skipping step 6
is how a number and its test drift apart.

1. **Find the primary source.** The platform's own help centre, developer reference or policy page.
   A secondary blog is admissible only when the platform publishes no number, and then the record's
   `note` says so. A number with no traceable source is not added at all.
2. **Decide the scope.** Platform-wide when the cap applies to every artifact of that kind; inside
   `formats.<fmt>` when a narrower artifact has a tighter cap (a media caption under a text post).
3. **Write the record.** `value` is the documented cap as a positive integer; `unit` is one of
   `characters`, `bytes`, `seconds`, `count` and defaults to `characters`; `source` is an array of
   the URLs you actually opened, each `http(s)` or a `docs/research/<file>.md#<anchor>` reference.
4. **Check the unit against the platform's own wording.** A documented UTF-16 or UTF-8 cap is not a
   code-point cap; record the real unit and put the discrepancy in `note`.
5. **Set `verified` to the date you read the source**, and bump the root `updated` value.
6. **Run the data validator.** `python tools/validate_specs.py` must exit 0. Then add a test to
   `tests/test_check_post.py` (repo root) with literal numbers: a draft exactly at the new value passes, one
   character over fails naming that `limit_key`. If the record is format-scoped, assert the format
   run applies it and that it overrides a same-named platform record. A new format also needs a
   `DEFAULT_KEY` entry in `tools/check_post.py` naming the key it is named for; without one the CLI
   falls back to checking every key in scope, which fails a long description against a title cap.
   When the format's body field is not its first key (a TikTok carousel is title 90, description
   4,000), keep the first key as the default and document the second run with `--key description`
   in the calling skill; do not repoint the tool's default.
7. **Run the suite** from the repo root: `uv run --with pyyaml --with pytest python -m pytest -q tests/`.

Change a limit's value only together with its test. A test left at the old number is a second,
quieter source of truth.

## What this does not check

A green run means "under the cap it checked" — the key the format is named for, or every key in scope
when the format has no entry. Read the list before treating it as a release signal.

- **Meaning.** Claims, logic, promises, sourcing, whether the post is worth reading.
- **Tone and voice.** `brand-voice` owns that; a clean run says nothing about how the draft sounds.
- **Platform policy.** Moderation categories, copyright, medical and financial claims, spam
  patterns, duplicate-content rules. A post can pass every cap and still be removed.
- **Media.** Image dimensions, file size, video duration, bitrate and aspect ratio are recorded in
  the data file but never evaluated by this tool against a text file.
- **Counts.** `hashtags` is counted (`#`-prefixed tokens). Any other `count`-unit key is
  unimplemented and makes the run exit 2, so it cannot pass silently.
- **Encoding reality.** A record may carry `counting` (`codepoints`, `utf16`, `utf8`); the checker
  honours it and defaults to code points. Set it when the platform's API counts differently — TikTok
  does (`utf16`). Threads' API counts bytes, but its record counts code points to match the app, so
  the gap is a margin the operator keeps, not a check.
- **Rendering.** Where a client truncates, how a fold falls, how a title is ellipsised.
- **Links and duplicates.** Unique-link caps, link-in-first-post rules, edit windows.

## Why the checker is not a linter

A linter can be waived. This gate cannot: an unknown platform, an unknown format, an empty scope, a
broken specs file or an unreadable draft all exit 2, and none of them prints a pass. The cost of that
strictness is that a new platform needs a data record before any draft for it can be checked at all —
which is the intended order, because a limit nobody sourced is the failure mode the file exists to
prevent.

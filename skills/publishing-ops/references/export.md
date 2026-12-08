# Exporting an approved queue entry

An approved queue entry is not yet a pasteable payload: the operator still has to
find the final text, the media refs, the slot and the platform fields the entry
does not carry. `tools/export_queue.py` closes that gap. It reads one entry,
re-runs the queue gate, and writes one Markdown checklist per platform into
`--out`. The operator pastes from the checklist by hand.

```sh
python tools/export_queue.py --entry entry.yaml --out out/
python tools/export_queue.py --entry entry.yaml --out out/ --json
```

The file is named after the platform (`telegram.md`, `tiktok.md`, `youtube.md`,
`threads.md`), so writing the same entry twice produces byte-identical files.

## What it does first

It imports `tools/check_queue.py`; it does not re-implement the entry rules. The
entry is the canonical mapping defined by `data/queue-entry.schema.json`, parsed
once and validated before anything is written. If the entry is not schedulable —
missing field, wrong type, unknown platform or format, a limit key that does not
resolve in `data/platform-specs.json`, or an approval revision that does not
match the entry revision — the command prints the findings with the same codes
and rendering as `python tools/check_queue.py --entry entry.yaml` and exits 2.

After the structural gate it refuses an entry whose recorded checks did not run
clean:

- any `checks.limits` record with `exit != 0` → `CHECK_FAILED`
- any `checks.voice` record with `status: fail` → `VOICE_FAILED`

`status` mirrors the voice tool, not a summary of it: exit 1 is `fail`, exit 0
with a `manual:` line is `manual`, and exit 0 with no `manual:` line is `pass`.
`manual` is a recorded result and exports; only `fail` refuses.

A failed check is a well-formed entry that must not ship. Fix the asset, re-run
the check, update the entry, and export again.

## What the checklist contains

For the platform's text fields (`caption`, `post_text`, `title`, `description`),
the exact characters from `final_text`, fenced by copy markers so nothing is
retyped. The checklist also prints:

- platform, format, `scheduled_for`, `revision`, `asset_id`;
- every media `ref` with its `alt` (or `NONE`);
- the hashtags found in the text;
- for YouTube and TikTok, the publish fields the pack does not model yet:

```text
UNSET: privacy, category, madeForKids
```

They are printed as `UNSET` on purpose. The entry cannot answer them, so the
operator must set them in the platform's upload form before scheduling.

No credential, approval sentence, token or API key is rendered.

## Exit codes

| Code | Meaning |
|---|---|
| 0 | One checklist written; `--json` reports its path |
| 2 | Entry invalid (same findings as `check_queue`), a recorded check failed, or the output directory/file cannot be written |

There is no exit 1 and no partial write: the checklist is rendered in memory and
written only after both gates pass.

## Non-goal: this does not publish

The export is a handoff, not an autopublisher. It opens no network connection,
holds no credentials, calls no platform API, schedules nothing, and posts
nothing. Scheduling and publication remain the human-gated steps in
`skills/publishing-ops/SKILL.md`; this tool only makes sure the operator pastes
the approved revision instead of re-typing it.

---
name: platform-specs
description: >-
  Turns "does this draft fit?" into a deterministic pass or fail by running the pack's limit
  checker against `data/platform-specs.json`, and keeps that data file honest. Produces a limit
  report: exit 0 with the scope that passed, or every violated limit as key, actual count and
  maximum. Run before a draft leaves the pack, after editing a caption that moves between
  platforms, when a platform skill needs a hard cap, or when a published number looks wrong.
  Not for judging whether the draft is good — voice is `brand-voice` and the opening is
  `hook-engine` — and not for approving or publishing it: that is `publishing-ops`.
license: MIT
metadata:
  version: 0.1.0
  platforms: [telegram, tiktok, youtube, threads]
  updated: 2026-12-08
---

# Platform specs
A platform limit is a number with a source and a date, not an opinion. The gate is a table lookup:
the draft either fits every recorded character cap or the run names each cap it broke. Nothing here
judges the draft. A caption that fits is still a bad caption; this skill only guarantees it will not
be rejected for length, and that the number it was checked against can be re-verified by opening
its source URL.

Counting is per record, because platforms disagree: `codepoints` (the default, `len(str)`), `utf16`
(UTF-16 code units, as TikTok's API counts) or `utf8` (bytes). Only TikTok's caption records set it
today; Threads is counted in code points to match the app even though its API counts bytes. A record
that omits `counting` counts code points. A trailing newline in the draft file is dropped, because
the platform never receives it. `hashtags` and manifest-backed file counts are evaluated; any other
`count` key is unimplemented and exits 2 rather than passing.
## When this fires
- A draft is about to leave the pack, and the next step is a human approval or a queue entry.
- A caption, title or description is being reused on a second platform: the same 1,100 characters
  pass a Telegram text post and fail a Telegram media caption.
- A platform skill needs a hard cap it can act on instead of a remembered number.
- The checker exits 2: either the call names a scope the data file does not define, or the data
  file itself is broken. Decide which before writing anything.
- A published post was cut off or rejected, and the data file's record for that platform is now
  suspect.

Not for judging quality: whether a draft sounds like the channel is `brand-voice`, whether the
opening earns the next second is `hook-engine`. Not for approval or publishing: `publishing-ops`
owns the human gate. A green run here is one condition met, not a release.
## The gate
Run from the repo root with the draft saved as UTF-8 text:

```sh
python tools/check_post.py --platform telegram --format caption --text-file draft.txt
```

`--platform` is required. `--format` scopes the run to that format's key; `--key` picks another
(`youtube/long` → `description`, `youtube/short` → `title`, `tiktok/video` → `caption`,
`tiktok/carousel` → `title`, `telegram/caption` → `caption`, `telegram/post` → `post_text`,
`telegram/poll` → `poll_question`, `threads/post` → `post_text`). A scope with `hashtags` checks it
beside the default key; `--all` checks every text/count limit. At least one of `--text-file`,
`--duration` or `--media-manifest` is required. `--specs` selects another data file and prints its
absolute path; outside the repo it needs `--allow-custom-specs`. `--json` is machine-readable. A
TikTok carousel is two fields: the default checks the 90-character title, `--key description` the rest.

`--duration SECONDS` checks the format's `video_seconds` record, or the platform's when no format is
given. It exits 2 when that exact scope has no duration record, so a missing number is not a pass.
`--media-manifest PATH` reads `{"files": [{"ref": "a.png", "width": 1280, "height": 720,
"bytes": 204800, "seconds": 42}]}` and checks every `bytes`, `seconds`, `media` dimension and
file-count record in scope. A record that applies but whose field the manifest lacks exits 2 naming
the field; a field no record asks for is ignored. Text and hashtag records are skipped, since a
manifest carries no text.

| Exit | Meaning | What the caller does |
|---|---|---|
| 0 | every checked limit for the scope is met | continue; do not read it as quality |
| 1 | at least one violation; each one printed as `key: actual unit exceeds maximum` | cut or re-scope the artifact, then re-run |
| 2 | usage error, unreadable file, or unknown platform, format, limit, duration or media record | fix the call or the data file; never treat as pass |

A violation is a frozen record with `limit_key`, `actual`, `maximum`, `message`, plus `minimum` when
a lower bound was broken. The CLI prints `message`; `--json` prints the fields under `violations`,
alongside the `platform` and `format` that were asked for.

Format limits are merged onto the platform limits, not substituted for them: a same-named key
replaces the platform entry, a new key adds a second cap. `check()` with no key applies that whole
merged scope, which answers "is this text too long for any cap here". The CLI narrows it to one key
so a normal run is not surprising: `--format long` on YouTube measures the description, and a
long-form title needs `--key title` (or `--format short`). A limit whose unit is not `characters` is
stored but outside the text check: `count` keys are counted (`hashtags`; any other `count` key exits
2 unless a manifest answers it as a file count) and `seconds` and `bytes` records are evaluated only
by `--duration` and `--media-manifest`.

Fail-closed rules, all exit 2:

- unknown platform, unknown format;
- a scope that resolves to no text limit at all (`no text limits defined`);
- a duration scope with no `video_seconds` record;
- a media scope with no media record, or a manifest that is unreadable, malformed, or missing a
  field an applying record needs;
- a specs file that is missing, unreadable, invalid JSON, or the wrong shape;
- a text file that is missing or not decodable as UTF-8.

None of these print a pass and none print a traceback. An unknown limit is an error, never a silent
green.
## The data file
`../../data/platform-specs.json` is the only source of numbers. Its shape is fixed by
`../../data/platform-specs.schema.json` and validated by `../../tools/validate_specs.py`.

```json
{
  "schema_version": 1,
  "updated": "2026-12-07",
  "platforms": {
    "telegram": {
      "display_name": "Telegram",
      "limits": {
        "post_text": {
          "value": 4096,
          "unit": "characters",
          "source": ["https://core.telegram.org/bots/api/methods/sendmessage"],
          "verified": "2026-12-07",
          "note": "One message body."
        }
      },
      "formats": {
        "caption": {
          "limits": {
            "caption": {
              "value": 1024,
              "unit": "characters",
              "source": ["https://core.telegram.org/bots/api/methods/sendphoto"],
              "verified": "2026-12-07"
            }
          },
          "notes": "Caption on a photo, video or document."
        }
      }
    }
  }
}
```

- Root: `schema_version` must be `1`, `updated` is a `YYYY-MM-DD` date, `platforms` is non-empty.
- Platform: `display_name`, `limits` and `formats` are required, all non-empty; `ranking_signals` is
  optional and does not feed the gate.
- Limit record: `value` is a positive integer, `unit` is one of `characters`, `bytes`, `seconds`,
  `count` and defaults to `characters` when omitted, `source` is a non-empty array of `http(s)` URLs
  or `docs/research/<file>.md#<anchor>` references, `verified` is the date the source was read.
  `note` is optional and carries the caveat that does not fit the value. `min` is an optional
  non-negative lower bound (the Telegram album is 2–10 items). `media` is an optional object with
  `max_bytes`, `min_width`, `max_width`, `min_height` or `max_height`; it marks a compound media
  record that `--media-manifest` evaluates, never a text length.
- A format's `limits` block is read on top of the platform's: a same-named key overrides, a new key
  adds a second cap that also applies.

Every limit in the shipped file, with its key path, value, unit, source and verification date, is in
`references/specs-reference.md`. Read that instead of running the tool when the job is to quote a
number.

Adding or correcting a limit is a seven-step edit ending in a test: `references/limit-maintenance.md`.
The same file lists what a green run does not cover — meaning, voice, policy, media without a
manifest, byte-counting platforms — and why the gate refuses rather than warns.
## Worked example
A 1,100-character caption for a Telegram photo. Save it as `draft.txt` and run the two scopes:

```sh
python tools/check_post.py --platform telegram --text-file draft.txt
```

```text
ok: telegram within limits
```

Then the scope it actually ships in:

```sh
python tools/check_post.py --platform telegram --format caption --text-file draft.txt
```

```text
caption: 1100 characters exceeds 1024
```

Exit 1, one violation, `limit_key` `caption`. The text post was legal because the platform cap is
4,096; the media caption is not, because the format cap is 1,024. Cut 76 characters and re-run to
exit 0. The machine-readable form of the failing run:

```sh
python tools/check_post.py --platform telegram --format caption --text-file draft.txt --json
```

```json
{
  "platform": "telegram",
  "format": "caption",
  "violations": [
    {
      "limit_key": "caption",
      "actual": 1100,
      "maximum": 1024,
      "message": "caption: 1100 characters exceeds 1024"
    }
  ]
}
```
## Failure modes
| Symptom | Cause | Fix |
|---|---|---|
| exit 2, `unknown platform` | typo, or the platform is not in the data file | use a key the file defines; add the platform only with sourced limits |
| exit 2, `unknown format` | the format name is not under that platform's `formats` | list the platform's formats in the data file; do not guess one |
| exit 2, `no text limits defined` | the scope holds only `seconds` or `bytes` records | drop `--format`, or record the text cap with its source |
| exit 2, `cannot read text file` | wrong path or wrong working directory | run from the repo root and pass a path that exists there |
| exit 0, but the app rejects the draft | a stricter artifact cap exists, or the platform counts bytes | record the tighter cap as its own sourced record, with the unit the platform uses |
| a text post passes, but the media caption is cut | the wrong scope was checked | re-run with `--format caption` or the platform's equivalent |
| numbers drift after a platform change | stale `verified` date | re-open the source, update value and date, update the test |
## References
- `references/specs-reference.md` — every recorded limit with key path, value, unit, source and
  verification date; read when quoting a number instead of running the checker.
- `references/limit-maintenance.md` — the add-a-limit procedure with its test step, the list of
  questions a green run does not answer, and the fail-closed rationale.

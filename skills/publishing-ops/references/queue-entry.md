# Queue entry

One YAML file per approved asset. The field set is canonical: `data/queue-entry.schema.json` is the
machine shape, `tools/check_queue.py` enforces the rules a schema cannot express, and both prose
definitions — this skill's `SKILL.md` and `skills/content-operator/references/weekly-loop.md` — show
the same block. If they disagree, this file and the schema win.

## Canonical field set

```yaml
asset_id: <platform-YYYYMMDD-slug>
platform: <telegram|tiktok|youtube|threads>
format: <format key under that platform in data/platform-specs.json>
revision: <hex, >=8 chars>
final_text: <string>
media: [{ref: <path>, alt: <string or NONE>}]
scheduled_for: <string>
approvals:
  account_id: <string>
  permalink: <string>
  channel: <string>
  words: <string>
  at: <string>
  revision: <must equal revision>
checks:
  limits: [{key: <string>, exit: <0|1|2>, ran_at: <string>}]   # a list, so multi-cap assets work
  voice: {status: <pass|fail|manual>, ran_at: <string>}
rollback: <string>
```

## Filled example

```yaml
asset_id: telegram-20261208-caption-move
platform: telegram
format: caption
revision: 9f2c1ab4
final_text: |
  Один приём, который мы перестали использовать: писать подпись
  до того, как выбрали кадр.

  Кадр решает, что в подписи останется. Обратный порядок даёт текст,
  который не помещается в 1 024 символа и режется на самом интересном.

  Как у вас: сначала текст или сначала кадр?
media:
  - ref: media/2026-12-08-move.png
    alt: "Два кадра рядом: подпись до и после"
scheduled_for: "2026-12-08 09:00 MSK"
approvals:
  account_id: "tg:123456789"
  permalink: "https://t.me/c/123456789/42"
  channel: "one-to-one chat with the approver"
  words: "yes, publish telegram-20261208-caption-move revision 9f2c1ab4"
  at: "2026-12-07 18:42 MSK"
  revision: 9f2c1ab4
checks:
  limits:
    - key: caption
      exit: 0
      ran_at: "2026-12-07 18:30 MSK"
  voice:
    status: manual
    ran_at: "2026-12-07 18:31 MSK"
rollback: Delete the post and say so in the pinned message.
```

## Field rules

- **`asset_id`** — `platform-YYYYMMDD-slug`, never reused. It is the key `content-analytics` reads
  results back against.
- **`platform`** — one of `telegram`, `tiktok`, `youtube`, `threads`.
- **`format`** — a key under that platform in `data/platform-specs.json`, not a platform-level
  guess. `video` is valid for `tiktok` and invalid for `telegram`.
- **`revision`** — the operator's hash of `final_text` plus media refs, at least 8 hex characters.
  The tool never computes it. `approvals.revision` must equal `revision`, so an edit invalidates
  the yes.
- **`final_text`** — the exact characters, byte for byte. The approval covers this text, not a
  draft that resembles it.
- **`media`** — every attachment, each with a non-blank `ref`; `alt: NONE` is the explicit no-alt
  decision. `[]` means no media.
- **`scheduled_for`** — date, time and timezone. "Tomorrow morning" is not a slot.
- **`approvals`** — `account_id` is the approver's own account, `permalink` is the message that
  can be checked later, `channel` is where the yes was said, `words` is the verbatim sentence,
  and `at` is when it was said. A blank one is not an approval.
- **`checks.limits`** — a list, one record per cap checked, so a multi-cap asset records every
  run. `key` must resolve through `tools.specs.limit`; `exit` is the checker's code (`0`, `1`, or
  `2`), not a summary. Re-run after every edit.
- **`checks.voice`** — `status` records what `tools/check_voice.py` did: exit 1 → `fail`; exit 0
  with any `manual:` line → `manual`; exit 0 with no `manual:` line → `pass`. A `pass` therefore
  requires an exit-0 run whose output has no manual checks. Neither report waives the other.
- **`rollback`** — one line the next person can act on at 2 a.m.: what comes down, who decides,
  how the audience is told. "Owner will handle it" is not one.

## Validate

From the repository root:

```sh
python tools/check_queue.py --entry entry.yaml
python tools/check_queue.py --entry entry.yaml --json
```

Exit 0 means the entry is valid, 1 means a rule is broken and the finding names the field, and 2
means the file is unreadable, is not a mapping, or is not valid YAML. The tool uses no network and
no clock; `ran_at`, `at` and `scheduled_for` are strings the operator writes.

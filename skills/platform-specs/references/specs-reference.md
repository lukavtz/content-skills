# Platform specs reference

Every limit recorded in `data/platform-specs.json`, read out of that file at write time.
The file's root `updated` value is **2026-12-08**. Key paths are absolute from the
document root, so a row can be grepped in the JSON without ambiguity.

A format row wins over a same-named platform row for the same platform: this is what
`--format` selects. `characters` rows are evaluated against a draft with `--text-file`,
`seconds` rows with `--duration` or a manifest, and `bytes`/`media`/file-count rows with
`--media-manifest`. `count` rows other than `hashtags` and `album_items` are not gated.

## Limits

| Platform | Scope | Key path | Value | Unit | Source | Verified |
|---|---|---|---|---|---|---|
| Telegram | platform | `platforms.telegram.limits.post_text` | 4096 | characters | https://core.telegram.org/bots/api/methods/sendmessage | 2026-12-07 |
| Telegram | `album` | `platforms.telegram.formats.album.limits.album_items` | 10 (min 2) | count | https://core.telegram.org/bots/api/methods/sendmediagroup | 2026-12-07 |
| Telegram | `caption` | `platforms.telegram.formats.caption.limits.caption` | 1024 | characters | https://core.telegram.org/bots/api/methods/sendphoto | 2026-12-07 |
| Telegram | `poll` | `platforms.telegram.formats.poll.limits.poll_question` | 300 | characters | https://core.telegram.org/bots/api/methods/sendpoll; https://limits.tginfo.me/en | 2026-12-07 |
| Telegram | `poll` | `platforms.telegram.formats.poll.limits.poll_option` | 100 | characters | https://core.telegram.org/bots/api/types/inputpolloption | 2026-12-07 |
| Telegram | `poll` | `platforms.telegram.formats.poll.limits.poll_options` | 12 (min 1) | count | https://core.telegram.org/bots/api/methods/sendpoll | 2026-12-07 |
| Telegram | `post` | `platforms.telegram.formats.post.limits.post_text` | 4096 | characters | https://core.telegram.org/bots/api/methods/sendmessage | 2026-12-07 |
| Threads | platform | `platforms.threads.limits.post_text` | 500 | characters | https://developers.facebook.com/documentation/threads/overview.md | 2026-12-07 |
| Threads | platform | `platforms.threads.limits.video_seconds` | 300 | seconds | https://developers.facebook.com/documentation/threads/overview.md | 2026-12-07 |
| Threads | `post` | `platforms.threads.formats.post.limits.post_text` | 500 | characters | https://developers.facebook.com/documentation/threads/overview.md | 2026-12-07 |
| Threads | `video` | `platforms.threads.formats.video.limits.video_seconds` | 300 | seconds | https://developers.facebook.com/documentation/threads/overview.md | 2026-12-07 |
| TikTok | platform | `platforms.tiktok.limits.caption` | 2200 | characters | https://developers.tiktok.com/docs/en/content-posting-api-reference-direct-post | 2026-12-07 |
| TikTok | platform | `platforms.tiktok.limits.hashtags` | 5 | count | https://www.planoly.com/blog/tiktok-5-hashtag-limit; https://buffer.com/resources/tiktok-hashtags-data/; docs/research/tiktok.md#4-concrete-limits | 2026-12-07 |
| TikTok | platform | `platforms.tiktok.limits.video_seconds` | 3600 | seconds | https://www.tiktok.com/support/faq_detail?id=7581821547946580492 | 2026-12-07 |
| TikTok | `carousel` | `platforms.tiktok.formats.carousel.limits.title` | 90 | characters | https://developers.tiktok.com/docs/en/content-posting-api-reference-photo-post | 2026-12-07 |
| TikTok | `carousel` | `platforms.tiktok.formats.carousel.limits.description` | 4000 | characters | https://developers.tiktok.com/docs/en/content-posting-api-reference-photo-post | 2026-12-07 |
| TikTok | `video` | `platforms.tiktok.formats.video.limits.caption` | 2200 | characters | https://developers.tiktok.com/docs/en/content-posting-api-reference-direct-post | 2026-12-07 |
| YouTube | platform | `platforms.youtube.limits.description` | 5000 | characters | https://support.google.com/youtube/answer/12948449 | 2026-12-07 |
| YouTube | platform | `platforms.youtube.limits.hashtags` | 60 | count | https://support.google.com/youtube/answer/6390658 | 2026-12-07 |
| YouTube | platform | `platforms.youtube.limits.thumbnail` | 52428800 (3840×3840 max, 640 min width) | bytes | https://support.google.com/youtube/answer/72431; https://developers.google.com/youtube/v3/docs/thumbnails/set | 2026-12-07 |
| YouTube | `long` | `platforms.youtube.formats.long.limits.description` | 5000 | characters | https://support.google.com/youtube/answer/12948449 | 2026-12-07 |
| YouTube | `long` | `platforms.youtube.formats.long.limits.video_seconds` | 900 | seconds | https://support.google.com/youtube/answer/71673 | 2026-12-07 |
| YouTube | `short` | `platforms.youtube.formats.short.limits.title` | 100 | characters | https://support.google.com/youtube/answer/57407 | 2026-12-07 |
| YouTube | `short` | `platforms.youtube.formats.short.limits.video_seconds` | 180 | seconds | https://support.google.com/youtube/answer/12779649 | 2026-12-07 |

## Record notes

A caveat that changes how a value should be used. The same text is in the record's `note`
field; it is repeated here because a number quoted without its caveat is the wrong number.

- `platforms.telegram.limits.post_text` — One message body. Community trackers also report 8,192 for Premium accounts; the documented Bot API cap is 4,096.
- `platforms.telegram.formats.album.limits.album_items` — One media group holds 2 to 10 items. The minimum is recorded as `min`; the maximum as `value`.
- `platforms.telegram.formats.poll.limits.poll_question` — Documented question cap is 300; community tracking reports 255, so a bot that must not fail should keep the question under 255.
- `platforms.telegram.formats.poll.limits.poll_options` — Number of answer options in one poll.
- `platforms.threads.limits.post_text` — The API counts emoji as UTF-8 bytes against 500, so this code-point check can pass a draft the API rejects. The 10,000-character text attachment is a separate artifact.
- `platforms.tiktok.limits.caption` — Content Posting API counts UTF-16 runes, so an emoji or an astral character costs 2 there and 1 in this code-point check. An in-app cap of 4,000 is widely reported but no TikTok page states it.
- `platforms.tiktok.limits.hashtags` — In-app cap reported by two third-party sources since mid-2025; the developer API does not enforce it. Practitioner evidence, not a TikTok statement.
- `platforms.tiktok.limits.video_seconds` — Uploaded file. The in-app camera records up to 600 seconds; API publishing caps most integrations at 180 seconds.
- `platforms.youtube.limits.description` — The description field. A title is the tighter text cap and lives on the formats below, so a title-only draft is checked with --format short.
- `platforms.youtube.limits.hashtags` — Above 60 hashtags YouTube ignores every hashtag on the video; at most 3 are shown above the title.
- `platforms.youtube.limits.thumbnail` — Desktop upload states 50 MB; the API states 50 MiB and 2 MiB for Movies. Dimensions are 3840×2160 (16:9) or 2160×3840 (9:16), minimum 640 px wide; the record stores the 3840 maximum side and 640 minimum width.
- `platforms.youtube.formats.long.limits.video_seconds` — Default cap before account verification. Verified accounts reach 12 hours or 256 GB, whichever is less.
- `platforms.youtube.formats.short.limits.title` — The Short's title is its caption. The same 100-character cap applies to a long-form title.
- `platforms.youtube.formats.short.limits.video_seconds` — Square or vertical, uploaded on or after 15 October 2024.

## Platform scope

| Platform key | Display name | Platform limits | Formats |
|---|---|---|---|
| `telegram` | Telegram | 1 | `album`, `caption`, `poll`, `post` |
| `threads` | Threads | 2 | `post`, `video` |
| `tiktok` | TikTok | 3 | `carousel`, `video` |
| `youtube` | YouTube | 3 | `long`, `short` |

## Regenerating this table

The table is a read-out, never an input: nothing in this file overrides the JSON. After any
edit to `data/platform-specs.json`, rebuild it from the data with this script, run from the
repo root. It prints markdown rows; paste them over the `## Limits` table and the notes list.

```sh
python - <<'PY'
import json
specs = json.load(open('data/platform-specs.json', encoding='utf-8'))
for name in sorted(specs['platforms']):
    p = specs['platforms'][name]
    scopes = [('platform', p['limits'])]
    scopes += [(f, p['formats'][f]['limits']) for f in sorted(p['formats'])]
    for scope, limits in scopes:
        base = f'platforms.{name}.formats.{scope}.' if scope != 'platform' else f'platforms.{name}.'
        for key, body in limits.items():
            scope_cell = scope if scope == 'platform' else f'`{scope}`'
            print('|', p['display_name'], '|', scope_cell, '|', f'`{base}limits.{key}`', '|',
                  body['value'], '|', body.get('unit', 'characters'), '|',
                  '; '.join(body['source']), '|', body['verified'], '|')
PY
```

Then run `python tools/validate_specs.py`: the JSON, not this file, is what CI checks.

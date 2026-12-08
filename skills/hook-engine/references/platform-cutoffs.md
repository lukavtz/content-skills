# Platform cutoffs

Where each channel actually cuts a hook off, as key paths into `data/platform-specs.json`. Values
change; keys do not, so a line that cites a key survives a platform update and a line that cites a
number does not.

## Resolving a key

- Platform level: `platforms.<platform>.limits.<key>`.
- Format override: `platforms.<platform>.formats.<fmt>.limits.<key>`, which wins over the
  platform-level entry of the same name.
- Missing key means the limit is unknown for that channel. Write the line without a number and
  name the key that is missing; never substitute an estimate.

Keys this skill uses, all in characters unless noted:

| Key | Unit | Constrains |
|---|---|---|
| `post_text` | characters | the body of a Telegram post, a Threads post |
| `caption` | characters | the caption attached to a video or a photo |
| `title` | characters | a video title, a photo-post title |
| `description` | characters | a video or listing description |
| `hashtags` | count | how many tags the platform will carry |
| `video_seconds` | seconds | maximum duration; sets the room a hook has to work in |

Formats that carry overrides: `post`, `caption`, `video`, `short`, `long`, `carousel`.

## Per channel

| Channel | Limit key (with source of the value) | What actually cuts the text off | Design rule |
|---|---|---|---|
| TikTok, video caption | `platforms.tiktok.formats.video.limits.caption` (2,200) | the cap is enforced at publish; no research file or spec key documents where the collapsed caption visually stops | land the gap in the first line; the total is a ceiling, not a target |
| TikTok, photo post | `platforms.tiktok.formats.carousel.limits.title` (90), `...description` (4,000) | the title is the line under the image and is the whole hook surface | treat the 90-character title as the hook; the description is the body |
| TikTok, opening seconds | no text key | nothing is truncated; the frame is visible all at once | design to the frame; the window is guidance, not a threshold — docs/research/tiktok.md#3-the-hook-window |
| YouTube, title | `platforms.youtube.formats.short.limits.title` (100; the same cap applies to a long-form title, so check it with `--format short`) | the cap is enforced at publish; no research file documents a truncation point on a surface, so treat every character as visible | land the belief in the first words anyway; a title that pays off only at character 90 is read by nobody |
| YouTube, description | `platforms.youtube.formats.long.limits.description` (5,000) | "first lines show before Show more" — docs/research/youtube.md#3-packaging | the first line is a second hook and must not repeat the title |
| YouTube, thumbnail | no text key | text is bounded by legibility at feed size, not by characters | one short phrase, checked at thumbnail size; the pair must not repeat the title |
| Telegram, post | `platforms.telegram.limits.post_text` (4,096) | no collapse point; the subscriber sees the post head in the channel | the first sentence must work read alone, because the reader may stop there |
| Telegram, media caption | `platforms.telegram.formats.caption.limits.caption` (1,024) | the cap is enforced at publish, not a visual truncation: a longer caption is rejected | same rule as a text post: the gap goes in sentence one |
| Threads, post | `platforms.threads.formats.post.limits.post_text` (500) | the cap is enforced at publish; the first line is the surface the feed shows most often, and replies carry a large share of views — docs/research/threads.md#1-how-distribution-works-as-documented | the first sentence carries the gap; 500 is generous, so it is not the design target |
| Threads, reply in a thread | `platforms.threads.limits.post_text` (500); no `comment` key is defined for Threads yet | a reply is shown under the post it answers | a reply hook must name what it answers, or it reads as a non sequitur |

TikTok's tag ceiling is `platforms.tiktok.limits.hashtags` and YouTube's is
`platforms.youtube.limits.hashtags`; neither belongs inside the opening line, but both cap what a
caption can spend on tags.

A TikTok carousel is two fields, and one run measures one key: plain `--format carousel` measures
the title. Check the description with its own run, from the pack root (`${CLAUDE_PLUGIN_ROOT}`)
when installed as a plugin, otherwise from the repository root:

```sh
python tools/check_post.py --platform tiktok --format carousel --text-file draft.txt
python tools/check_post.py --platform tiktok --format carousel --key description --text-file draft.txt
```

Channels whose cutoff is behavioural rather than textual — the swiped video frame, the thumbnail at
feed size — have no key, and that is not a gap in the table. A number for the visible slice of a
TikTok caption is not in the spec file and not in the research files, so this skill carries none.

## Citation rules for a number

A figure may appear in a hook only if it resolves one way:

- a key in `data/platform-specs.json`, quoted as `platforms.<p>.limits.<key>`, or
- a section of a research file, quoted as `docs/research/<file>.md#<anchor>`.

Anything else is a remembered figure and does not go into the line. Two figures from the same
channel can disagree — for example the Telegram question cap, where the Bot API says 300 and
community tracking says 255 — so quote the source next to the number when the sources differ
(docs/research/telegram.md#2-concrete-limits-an-operator-hits).

## Checking a draft

1. Resolve every key the draft depends on; list which were missing.
2. Count the characters of the exact string the viewer sees first — the first sentence, the visible
   title prefix — not the whole file.
3. Run the pack's limit gate: `python tools/check_post.py --platform <p> [--format <fmt>]
   --text-file <draft>`. Exit 0 means inside every character limit, exit 1 lists violations with
   the key that failed, exit 2 means an unknown platform, format, or key, which is not a pass.
4. Re-read the hook against the failure modes in `../SKILL.md`. A hook inside every limit can still
   overpromise, and the gate cannot see that.

# Packaging worksheet — literal fill-in

One worksheet per upload. Copy the block for the machine you are shipping to, delete the other,
replace every `<...>`. A field left as a placeholder is an upload that is not ready.

Character limits are checked with the pack's checker, not by eye:

```sh
python tools/check_post.py --platform youtube --format long --text-file description.txt
python tools/check_post.py --platform youtube --format short --text-file title.txt
```

`--format long` reads only the description key; a long-form **title** is checked with `--format
short`, which is where `platforms.youtube.formats.short.limits.title` = 100 characters lives — the
same cap YouTube applies to a long-form title (`data/platform-specs.json` note on that record).
Description is `platforms.youtube.formats.long.limits.description` = 5,000.
Thumbnail has no key in `data/platform-specs.json`; its dimensions are in
docs/research/youtube.md#3-packaging and are checked by hand in step 2.

## Long-form worksheet

```markdown
---
machine: long-form
working_title: <the claim, in the audience's words>
runtime: <m:ss>
promise: <the question the card promises, one line>
payoff_at: <m:ss, where the video answers it>
beats_owner: retention-script
---

## 1. The pair

thumbnail_object: <the one object in the image, named>
thumbnail_text: <0-3 words burned into the image, or NONE>
title: <the claim>
title_chars: <n>/100  (key: platforms.youtube.formats.short.limits.title)
two_words: <the two words a viewer keeps after the glance>
gap_test: <the question those two words leave open>
repeat_test: <does the image repeat the title? yes = rebuild one half>
disagree_test: <could the pair be two different videos? yes = rebuild one half>

## 2. The thumbnail file

dimensions: <3840x2160 long-form | 2160x3840 Shorts>
aspect: <16:9 | 9:16>
min_size: <>= 640 px on the short side>
file_size: <MB, desktop limit 50>
legible_at: <640 px check: yes/no, and what was unreadable>

## 3. The description

line_1: <second pitch; must not repeat the title>
line_2: <the concrete detail the card withheld>
query_words: <the search phrase the audience uses, verbatim, by line 3>
chapters: <see step 5>
links_credits: <after the chapters, never before>
description_chars: <n>/5000  (key: platforms.youtube.formats.long.limits.description)

## 4. The first 30 seconds

title_restated_in_open: <yes/no — yes means cut it>
object_on_screen_by: <m:ss>
answer_previewed_before_payoff: <yes/no — yes means cut it>
debt_open_across_0:30: <which debt, per the retention-script sheet>
promise_beat_bounds: <the "Promise and roadmap" row, start-end>

## 5. Chapters

| # | timestamp | name | beat it starts |
|---|---|---|---|
| 1 | 00:00 | <name> | <beat n> |
| 2 | <m:ss> | <name> | <beat n> |
| 3 | <m:ss> | <name> | <beat n> |

checks: first is 00:00 <yes/no>; at least three <yes/no>; ascending <yes/no>;
every gap >= 10 s <yes/no>; every name is a search phrase a viewer would type <yes/no>

## 6. Hashtags and pin

hashtags: <at most 3 shown beside the title, chosen from the subject>
hashtag_count: <n>/60 ceiling  (key: platforms.youtube.limits.hashtags)
pinned_comment: <one question that produces replies, or the correction the description cannot hold>
pin_is_second_description: <yes = rewrite>

## 7. End screen

window: <last 5-20 s, start m:ss-end m:ss>
elements: <up to four at 16:9>
after_payoff: <yes/no — no means move it>
```

## Shorts worksheet

```markdown
---
machine: shorts
runtime: <m:ss, <= 3:00>  (key: platforms.youtube.formats.short.limits.video_seconds)
built_as: feed | clip
premise_in_frame_1: <what frame one shows without sound or title>
caption: <the Short's title; a search surface, not an on-screen card>
caption_chars: <n>/100  (key: platforms.youtube.formats.short.limits.title)
last_frame: <what it shows>
loop_test: <does the last frame re-read frame one? yes/no — no means the replay is not earned>
```

The clip/feed field is not cosmetic. `clip` means the premise was established in a long video and
this file starts mid-context; `feed` means frame one has to carry object, change and gap alone,
because nothing on screen explains it and the viewer's alternative is the next Short. A `clip`
shipped unchanged to the feed is the failure `SKILL.md` names under Shorts.

## Rejecting a worksheet

Reject and refill when any of these is true:

- the two-word glance leaves a topic instead of a question;
- the image repeats the title, or the pair could be two different videos;
- the thumbnail is unreadable at 640 px;
- line 1 of the description repeats the title;
- a chapter cuts through a beat, or a gap is under 10 seconds;
- the open restates the title, or previews the answer;
- more than one pin, or the pin is a second description;
- a Short's frame one needs the caption to make sense.

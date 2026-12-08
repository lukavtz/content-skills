# Approval card

The card is what the approver reads before saying yes. It is not a summary of the asset and not a
pointer to it: every field the decision rests on is printed, in this order, so a yes can be given
after reading one screen and nothing else. Copy the block, fill it, and present it whole. A card
missing a field is not presentable, and an approval taken against an incomplete card is not an
approval.

## The block

```
ASSET       <asset_id>  ·  revision <first 8 chars of sha256>
PLATFORM    <telegram | tiktok | youtube | threads>  ·  format <format key>
PUBLISH AT  <YYYY-MM-DD HH:MM TZ>   (<n>h from now)

--- FINAL TEXT (exactly as it will publish) ---
<the characters, byte for byte, including line breaks and links>

--- END TEXT ---

LIMITS      <scope> checked <YYYY-MM-DD HH:MM>
            <limit_key> = <actual>/<value> characters  → within
            or  FAIL: <limit_key> <actual> exceeds <value>
VOICE       pass against voice.md (updated <YYYY-MM-DD>)
MEDIA       1. <path>  alt: "<alt text or NONE>"
            2. ...
CHANGED     since you last saw this (<YYYY-MM-DD HH:MM>):
            - <what changed, quoted>
            or: nothing changed

TO APPROVE  reply with "yes" for <asset_id> revision <8 chars>
TO REFUSE   reply "no" — the asset returns to <stage>
```

## Field rules

- **`ASSET` and `revision`** — the revision tracks the text and the media refs. Any edit produces a
  new revision; the card always shows the current one.
- **`PUBLISH AT`** includes the timezone and the time from now. "Tomorrow morning" is not a time.
- **`FINAL TEXT`** is the artifact, not a description of it. If the text carries a link, the link is
  in the block. If it is a caption for media, the caption is in the block and the media is listed
  below it. Whitespace and blank lines matter: they are what the reader sees.
- **`LIMITS`** names the scope that was checked (`telegram/caption`, not "telegram"), the key, the
  actual count, and the cap. A pass with no number is a claim, not a check.
- **`VOICE`** names the profile it was checked against and its date. A pass against a stale
  `voice.md` is a pass against a document nobody owns.
- **`MEDIA`** lists every file that will attach, and `NONE` when there is none. An empty list and a
  missing list look the same to a reviewer; only one of them is a decision.
- **`CHANGED`** is the field that makes approval mean something. Quote the change; "minor edits" is
  not a change description. On a first presentation, print the whole text and write
  `first presentation`.
- **`TO APPROVE`** asks for a sentence, not a reaction. The emoji is the thing this card exists to
  stop.

## Filled example

```
ASSET       telegram-20261208-caption-move  ·  revision 9f2c1ab4
PLATFORM    telegram  ·  format caption
PUBLISH AT  2026-12-08 09:00 MSK   (14h from now)

--- FINAL TEXT (exactly as it will publish) ---
Один приём, который мы перестали использовать: писать подпись
до того, как выбрали кадр.

Кадр решает, что в подписи останется. Обратный порядок даёт текст,
который не помещается в 1 024 символа и режется на самом интересном.

Как у вас: сначала текст или сначала кадр?

--- END TEXT ---

LIMITS      telegram/caption checked 2026-12-07 19:00
            caption = 270/1024 characters  → within
VOICE       pass against voice.md (updated 2026-12-03)
MEDIA       1. media/2026-12-08-move.png  alt: "Два кадра рядом: подпись до и после"
CHANGED     since you last saw this (2026-12-07 18:30, before the check):
            - last line changed from "Согласны?" to "Как у вас: сначала текст или сначала кадр?"
            - link to the tool removed (it read as a pitch in the last line)

TO APPROVE  reply with "yes" for telegram-20261208-caption-move revision 9f2c1ab4
TO REFUSE   reply "no" — the asset returns to stage 4 (adapt)
```

Reading this card takes the approver to the only four things that can be wrong: the words, the
platform, the timing, and what changed. Everything else on the card is a check that already ran, and
the approver can re-run either report instead of taking the card's word for it. The 1,024 in the
example is `platforms.telegram.formats.caption.limits.caption`; a text post in the same scope would
carry `platforms.telegram.limits.post_text` = 4,096 instead, and the scope line says which one ran.

## Refusal and revision

- **"no"** sends the asset back to the stage named on the card and closes this card. Keep it; the
  next card for the same asset quotes the refusal.
- **"yes, but ..."** is a refusal with the next instruction attached. The edit is made, checks 1 and
  2 re-run, a new revision is cut, and a new card is presented.
- **No answer** is neither. Ask once, by name, with the card; then wait. Silence never becomes an
  approval by elapsed time.
- **A yes older than the revision** does not transfer. The queue entry's `approvals.revision` must
  equal its `revision`, and the card's diff line is how the approver knows they are looking at the
  text they are approving.

## Presentation channels

The card goes where the approver actually reads: a chat, an issue, a document — a place with
persistence and a timestamp, so the yes can be quoted back into the queue entry. A card shown in a
transient session that leaves no record cannot be the basis of a record. If the approver answers in
that session anyway, copy the verbatim sentence, the time and the channel into the entry; without
those three, the yes is not quotable and the asset is waiting.

## Why the card exists

Approval has two failure modes and the card closes both. The first is approving a summary — a
"here's the gist" that omits the line that will embarrass the operator. The second is approving a
revision that then changes, which makes the approval cover text the approver never read. Printing
the exact text and the exact diff makes the first impossible to do accidentally and the second
visible if it happens. Everything else is the record-keeping that lets a later reader reconstruct
the decision.

# Shooting brief — literal fill-in

One brief per video. It is the only document the operator films from. Copy the block, delete what
does not apply, replace every `<...>`. A placeholder left in a row is an unfilmed row.

Section references (`§2`, `§4`) point into `docs/research/tiktok.md`; the two used here are
`#2-video-length-vs-completion` and `#4-concrete-limits`. Tags keep the research's meaning:
**D** documented by TikTok, **M** measured over a stated sample, **P** practitioner inference.

Two rules make it literal:

1. **Beats are `retention-script`'s.** The row names and the second boundaries are copied from
   that skill's beat sheet verbatim. This brief adds the three layers the beat sheet does not own:
   what is in frame, the spoken line, the burned-in text. It never renames a beat, never moves a
   boundary, never adds a row.
2. **Every row is shootable as written.** "Show the dashboard" is not a row. "Editor's screen,
   cursor on Send, 0:08" is. If a second camera, a prop or a cut is needed to make the row true,
   the row says so.

## Header

```markdown
---
title: <working title, or the promise in one line>
runtime: <m:ss>
shape: <30 | 60 | long>
promise: <the question the hook opened, in the hook source's own words>
hook_source: <hook-engine family + the line that pays it>
payoff_beat: <beat number>
ending: <loop | hard ending + the one ask>
capture: <phone vertical 9:16 | screen recording 9:16 | both>
audio: <original voice | commercial library track "name" | voice + track bed>
canonical_beats: retention-script
---

## Caption
<first line: the gap, written for the expansion tap>
<second line: what the video is, in the words a viewer would search>
<3–5 topical hashtags, no #fyp>

## Cover / first frame
<what the thumbnail-equivalent frame shows; must be frame one of the video, not a still taken later>
```

`audio` is one decision for the whole video. A row does not drift between voice, track and silence
unless the header says so.

## Shot rows

| # | Beat (from `retention-script`) | Seconds | In frame | Spoken line | On-screen text | Sound |
|---|---|---|---|---|---|---|
| 1 | <Debt> | 0:00–0:03 | <one visible thing, already in the result state> | <the words, one breath> | <3–6 words, the same gap, other angle> | <voice / track / silence> |
| 2 | <Stake> | 0:03–0:08 | <the receipt, the object, the number> | <...> | <...> | <...> |
| 3 | <Partial answer> | 0:08–0:14 | <new place or artifact> | <...> | <...> | <...> |
| 4 | <Complication> | 0:14–0:21 | <hands on the thing, the demonstration> | <...> | <...> | <...> |
| 5 | <Payoff> | 0:21–0:27 | <before and after in one frame> | <...> | <...> | <...> |
| 6 | <Landing> | 0:27–0:30 | <end frame that re-reads frame one> | <...> | <...> | <...> |

For the 60-second shape use the eight names — Debt, Promise and proof stub, First proof, Re-hook,
Escalation, Countercase, Payoff, Landing. For long-form use the eleven, unchanged. Beat boundaries
come from the beat sheet; do not re-derive them here.

## Per-row checks

Fill this once per brief, not per row. Any `no` sends the brief back.

| Check | Where it is verified | Pass |
|---|---|---|
| Rows sum to `runtime` with no gap or overlap | Seconds column | <yes/no> |
| No two consecutive rows share an on-screen state | In frame column | <yes/no> |
| Spoken line and on-screen text are not the same sentence | columns 5 and 6 | <yes/no> |
| Frame one makes sense with sound off | row 1 in frame + on-screen | <yes/no> |
| One ask, inside the payoff beat | Landing row | <yes/no> |
| No "wait for it", no rewatch bait | Landing row spoken line | <yes/no> |
| Runtime sits in a chosen bucket on purpose (see `SKILL.md` § Length) | header | <yes/no> |

## Filled example — 30 seconds

Input: the hook was Family F2, cost already paid. One receipt: eleven weeks of falling replies. The
beat sheet is `retention-script`'s 30-second six-beat skeleton, boundaries unchanged.

```markdown
---
title: why the newsletter moved from daily to weekly
runtime: 0:30
shape: 30
promise: the move cost replies and the count explains it
hook_source: F2 cost already paid — "daily for eleven weeks made the replies fall"
payoff_beat: 5
ending: hard ending, next-video pointer
capture: screen recording 9:16 + one phone shot of the desk
audio: original voice, no music
canonical_beats: retention-script
---

## Caption
eleven weeks of daily sends, and the reply count kept falling.
the rule we replaced daily sending with, and the one number behind it.
#newsletter #emailmarketing #creators

## Cover / first frame
The replies panel, last week's bar visibly shorter than week one's, cursor hovering.
```

| # | Beat | Seconds | In frame | Spoken line | On-screen text | Sound |
|---|---|---|---|---|---|---|
| 1 | Debt | 0:00–0:03 | replies panel, week one tall, last week short, both visible | "eleven weeks of daily sending, and this is the last week." | "11 weeks. falling." | voice |
| 2 | Stake | 0:03–0:08 | cursor on the Send button of a daily draft | "same list, same writing, more sends, fewer replies." | "same list. fewer replies." | voice |
| 3 | Partial answer | 0:08–0:14 | editor's screen, the two drafts side by side | "so we stopped rewriting and looked at what the daily send actually did." | "not the writing." | voice |
| 4 | Complication | 0:14–0:21 | the desk shot, notebook with the rule written by hand | "daily trained people to ignore it, and the urgent send had nowhere left to stand." | "daily trained them to skip." | voice |
| 5 | Payoff | 0:21–0:27 | the same replies panel, weekly bar overlaid on daily | "weekly, plus one rule: only send when it would still matter next monday." | "weekly. one rule." | voice |
| 6 | Landing | 0:27–0:30 | first frame again, last week's bar now the tallest | "the rule is the next video." | "the rule → next" | voice |

### Why each row passes

- Seconds sum to 0:30 with no gap; the boundaries are the skeleton's, unchanged.
- In frame changes every row: panel → button → editor → desk → panel → panel-with-difference. The
  last two are the same object at a different state, which is the loop rule for a hard ending.
- Row 1 spoken ("eleven weeks of daily sending, and this is the last week") and on-screen ("11
  weeks. falling.") are different sentences about one gap.
- Sound off: row 1 still reads — a collapsing bar chart with "11 weeks. falling." burned in.
- One ask, in the Landing row only, and it continues the payoff.
- No withholding: the payoff arrives at 0:21 because the beat sheet places it there, not because a
  later line teases it.
- Runtime 0:30 sits at the top of the 15–30 s measured bucket (M §2) and is the cheapest experiment
  while the channel's finish rate is unknown.

## Rejection list

Reject and refill when any is true:

- a beat name or second boundary differs from the `retention-script` sheet;
- a row has no `In frame` entry, or its entry is a topic rather than a visible thing;
- two consecutive rows keep the same frame, place or shot size;
- the on-screen text repeats the spoken line;
- the header's `audio` is contradicted by a row;
- the Landing row carries more than one ask, or the ask is a new topic;
- the last frame does not re-read frame one when `ending: loop`;
- the runtime was chosen before the debts were counted;
- any `<...>` survives.

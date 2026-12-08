<div align="center">

**English** · [Русский](#русский)

</div>

# Skill template — copy the shape, not the words

```markdown
---
name: <dir-name>
description: >-
  <What it produces, then the trigger branches. 1-3 sentences, ≤1024 chars. Name the
  situations that select this skill and the sibling that is the wrong choice.>
license: MIT
metadata:
  version: 0.1.0
  platforms: [telegram, tiktok, youtube, threads]   # subset
  updated: 2026-12-07
---

# <Title>

<One paragraph: the mechanism. Why this works, stated as a cause, not a promise.>

## When this fires

- <situation>
- <situation>

Not for <the adjacent job> — that is `<sibling-skill>`.

## Inputs

| Input | Where it comes from | Missing? |
|---|---|---|
| voice profile | `skills/brand-voice/` output | run brand-voice first |
| ... | | |

## Steps

1. **<verb>** — <what, and the completion criterion>.
2. ...

## Worked example

<Concrete. Real numbers where the platform has them. Show input → output, not adjectives.>

## Failure modes

| Symptom | Cause | Fix |
|---|---|---|

## References

- `references/<file>.md` — read when <branch>.
```

## Rules

- Body ≤200 lines. Over that, the section belongs in `references/`.
- Every number either cites `data/platform-specs.json` (by key) or `docs/research/<file>#anchor`.
- Imperative voice, second person implied. No "you should consider".
- No banned patterns: `TODO`, `TBD`, `lorem`, `viral hack`, `guaranteed`, `secret algorithm`.

---

<div align="center">

[English](#skill-template--copy-the-shape-not-the-words) · **Русский**

</div>

# Шаблон навыка — копируйте форму, а не слова

<a name="русский"></a>

```markdown
---
name: <dir-name>
description: >-
  <What it produces, then the trigger branches. 1-3 sentences, ≤1024 chars. Name the
  situations that select this skill and the sibling that is the wrong choice.>
license: MIT
metadata:
  version: 0.1.0
  platforms: [telegram, tiktok, youtube, threads]   # subset
  updated: 2026-12-07
---

# <Title>

<One paragraph: the mechanism. Why this works, stated as a cause, not a promise.>

## When this fires

- <situation>
- <situation>

Not for <the adjacent job> — that is `<sibling-skill>`.

## Inputs

| Input | Where it comes from | Missing? |
|---|---|---|
| voice profile | `skills/brand-voice/` output | run brand-voice first |
| ... | | |

## Steps

1. **<verb>** — <what, and the completion criterion>.
2. ...

## Worked example

<Concrete. Real numbers where the platform has them. Show input → output, not adjectives.>

## Failure modes

| Symptom | Cause | Fix |
|---|---|---|

## References

- `references/<file>.md` — read when <branch>.
```

## Правила

- Тело ≤200 строк. Сверх этого раздел принадлежит `references/`.
- Каждое число либо цитирует `data/platform-specs.json` (по ключу), либо
  `docs/research/<file>#anchor`.
- Повелительное наклонение, второе лицо подразумевается. Никаких «вам стоит рассмотреть».
- Без запрещённых паттернов: `TODO`, `TBD`, `lorem`, `viral hack`, `guaranteed`,
  `secret algorithm`.
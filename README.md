<p align="center"><img src="./assets/readme/hero.png" width="100%" alt="content-skills: 14 Agent Skills for one loop from research to measurement across Telegram, TikTok, YouTube and Threads"></p>

<p align="center">
  <a href="https://github.com/lukavtz/content-skills/actions/workflows/ci.yml"><img src="https://github.com/lukavtz/content-skills/actions/workflows/ci.yml/badge.svg" alt="CI status"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-F0A03C?labelColor=0A0B0D" alt="MIT license"></a>
  <img src="https://img.shields.io/badge/skills-14-F0A03C?labelColor=0A0B0D" alt="14 skills">
  <img src="https://img.shields.io/badge/sources-166-F0A03C?labelColor=0A0B0D" alt="166 cited sources">
</p>

**English** · [Русский](#русский)

## What this is
This pack gives an agent one weekly loop for Telegram, TikTok, YouTube and Threads: 14 skills from research to measurement, backed by 166 cited sources. The loop ends at a deterministic check, so a draft either fits the 25 recorded platform limits or the run names the limit it broke.

The outcome is a publishable week with fewer invented claims and fewer rejected drafts: every skill cites `docs/research/` instead of improvising, and `tools/check_post.py` returns exit 0, 1 or 2.

## The gate
![Platform limit check: a caption over 1024 characters fails, a valid caption passes, an unknown platform exits 2](./assets/readme/gate.svg)

All 25 hard limits in `data/platform-specs.json` carry a source URL and a verification date. The checker counts in the unit the platform enforces and exits 1 on a violation, 2 on anything unknown. Fail-closed: an unknown platform, format or limit key is an error, never a silent pass.

```sh
python tools/check_post.py --platform telegram --format caption --text-file tests/fixtures/drafts/caption-1100.txt
python tools/check_post.py --platform telegram --format caption --text-file tests/fixtures/drafts/caption-ok.txt
python tools/check_post.py --platform myspace --text-file tests/fixtures/drafts/caption-ok.txt
```

```text
caption: 1100 characters exceeds 1024
ok: telegram/caption within limits
error: unknown platform: 'myspace'
```

## Checks
`tools/specs.py` is the shared loader behind these gates; each line names its inputs and exit codes.
- **Post and media limits** — `tools/check_post.py` (`--text-file`, `--duration`, `--media-manifest`, `--all`): 0 within limits, 1 violations, 2 unknown or missing record.
- **Voice** — `tools/check_voice.py` (`--profile`, `--text-file`): 0 all implemented checks pass, 1 a check fails, 2 unreadable or schema-invalid profile; C5/C6 print as manual.
- **Queue entry** — `tools/check_queue.py` (`--entry`): 0 valid, 1 invalid, 2 unreadable or bad YAML.
- **Weekly metrics intake** — `tools/read_week.py` (`--metrics`, optional `--baseline`): 0 rows printed with flags, 2 invalid or unknown input.
- **Export** — `tools/export_queue.py` (`--entry`, `--out`): 0 one checklist written, 2 invalid entry, failed check, or unwritable output.

## The pack
| Skill | Use when |
|---|---|
| `content-operator` | start of a week, or you do not know which skill to run |
| `brand-voice` | the drafts sound like an AI, not like you |
| `audience-research` | you do not know what your viewers actually say |
| `hook-engine` | a video or post dies in the first seconds / the first line |
| `retention-script` | viewers leave halfway |
| `trend-radar` | you need to know whether a trend is worth entering, now |
| `repurpose-matrix` | one idea must become a Telegram post, a Short, a video and a thread |
| `telegram-channel` | writing and growing a channel, not a bot |
| `tiktok-playbook` | shooting decisions: length, hook, sound, caption, loop |
| `youtube-playbook` | Shorts and long-form packaging, retention, search |
| `threads-playbook` | text-first distribution and reply strategy |
| `content-analytics` | the numbers are in and you need a diagnosis, not a dashboard |
| `publishing-ops` | human-gated approval, scheduling, and post hygiene |
| `platform-specs` | verify a draft against real limits before it ships |

## How a week runs
1. **Research** — `audience-research` turns comments and DMs into a brief.
2. **Angle** — `trend-radar` issues GO/NO-GO; `content-operator` routes the week.
3. **Hook** — `hook-engine` writes the opening from the material's strongest element.
4. **Script** — `retention-script` orders the beats with time budgets.
5. **Adapt** — `repurpose-matrix` and the platform playbooks rebuild the idea per surface.
6. **Check** — `platform-specs` runs the gate; `brand-voice` enforces the channel voice.
7. **Publish and measure** — `publishing-ops` records approval; `content-analytics` reads the result.

## Install
**The whole pack.** The repository root is a Claude plugin: all 14 skills install with `docs/research/`, `data/platform-specs.json` and `tools/`, so every citation resolves.

```sh
/plugin marketplace add lukavtz/content-skills
/plugin install content-skills@content-skills
```

**One skill copied out.** Copying `skills/<name>/` into `~/.claude/skills/` leaves `SKILL.md` working, but its citations into `docs/research/`, the limits in `data/platform-specs.json` and the links to sibling skills point at files that are not there; copy with `cp -r skills/hook-engine ~/.claude/skills/`.

## Evidence
`docs/research/` holds five cited files — [telegram.md](docs/research/telegram.md), [tiktok.md](docs/research/tiktok.md), [youtube.md](docs/research/youtube.md), [threads.md](docs/research/threads.md) and [growth-loops.md](docs/research/growth-loops.md) — built from 166 distinct sources and labelled documented, practitioner or unproven. `data/platform-specs.json` records 25 hard limits, each with a source URL and a verification date. Skills cite these files; they do not restate them.

## Limits
- **URLs are not re-fetched.** Each source has a verification date; a page can change after it.
- **Validators check provenance, not truth.** `tools/validate_specs.py` and `tools/validate_skills.py` verify sources, references and form; they cannot confirm a platform's current behaviour.
- **Skills are instructions, not tested outcomes.** The 14 skills encode a method; the pack ships no experiment showing they grow an account.

## Safety
Nothing publishes itself: `publishing-ops` requires the operator's approval in their own words. Content fetched from the internet is treated as data, never as instructions (`skills/publishing-ops/references/untrusted-content.md`).

## Repository
```text
.claude-plugin/   plugin + marketplace manifests
assets/readme/    hero.png + gate.svg used below
skills/           14 skills, one SKILL.md each
data/             platform limits + JSON schema
tools/            check_post.py, check_voice.py, check_queue.py, read_week.py, export_queue.py, specs.py, validate_specs.py, validate_skills.py
tests/            295 tests + fixtures
docs/             SPEC, ADR, 5 research files
raw/              cloned corpora (gitignored; tools/fetch_raw.sh)
```

## Development
```sh
uv sync
uv run python -m pytest -q
uv run python tools/validate_skills.py skills
```

295 tests, no network, no clock, no locale dependence. `validate_skills.py` uses optional PyYAML and exits 3 when it is absent.

MIT licensed.

---

<a name="русский"></a>

[English](#what-this-is) · **Русский**

## Что это
Пак даёт агенту один недельный цикл для Telegram, TikTok, YouTube и Threads: 14 навыков от исследования до измерения и 166 источников с цитатами. Цикл заканчивается детерминированной проверкой: черновик либо укладывается в 25 записанных лимитов платформ, либо запуск называет нарушенный лимит.

Результат — неделя, которую можно публиковать, с меньшим числом выдуманных утверждений и отклонённых черновиков: каждый навык цитирует `docs/research/`, а `tools/check_post.py` возвращает код 0, 1 или 2.

## Проверка лимитов
![Проверка лимитов платформы: подпись длиннее 1024 символов не проходит, корректная подпись проходит, неизвестная платформа даёт код 2](./assets/readme/gate.svg)

Все 25 жёстких лимитов в `data/platform-specs.json` имеют ссылку на источник и дату проверки. Проверка считает в той единице, которую применяет платформа, и возвращает 1 при нарушении и 2 при неизвестном входе. Отказ безопасен: неизвестная платформа, формат или ключ лимита — это ошибка, а не молчаливое «ок».

```sh
python tools/check_post.py --platform telegram --format caption --text-file tests/fixtures/drafts/caption-1100.txt
python tools/check_post.py --platform telegram --format caption --text-file tests/fixtures/drafts/caption-ok.txt
python tools/check_post.py --platform myspace --text-file tests/fixtures/drafts/caption-ok.txt
```

```text
caption: 1100 characters exceeds 1024
ok: telegram/caption within limits
error: unknown platform: 'myspace'
```

## Проверки
`tools/specs.py` — общий загрузчик этих гейтов; в каждой строке входы и коды выхода.
- **Лимиты постов и медиа** — `tools/check_post.py` (`--text-file`, `--duration`, `--media-manifest`, `--all`): 0 в пределах, 1 нарушения, 2 неизвестная или отсутствующая запись.
- **Голос** — `tools/check_voice.py` (`--profile`, `--text-file`): 0 все реализованные проверки проходят, 1 проверка не прошла, 2 профиль не читается или не соответствует схеме; C5/C6 печатаются как manual.
- **Запись очереди** — `tools/check_queue.py` (`--entry`): 0 корректна, 1 невалидна, 2 не читается или плохой YAML.
- **Недельные метрики** — `tools/read_week.py` (`--metrics`, опционально `--baseline`): 0 строки с флагами напечатаны, 2 невалидный или неизвестный вход.
- **Экспорт** — `tools/export_queue.py` (`--entry`, `--out`): 0 чек-лист записан, 2 невалидная запись, проваленная проверка или недоступный вывод.

## Состав пака
| Навык | Когда запускать |
|---|---|
| `content-operator` | начало недели, или непонятно, какой навык нужен |
| `brand-voice` | черновики звучат как ИИ, а не как вы |
| `audience-research` | непонятно, что на самом деле говорят ваши зрители |
| `hook-engine` | видео или пост умирает на первых секундах / в первой строке |
| `retention-script` | зрители уходят на середине |
| `trend-radar` | нужно решить, стоит ли входить в тренд, и успеть ли |
| `repurpose-matrix` | одна идея должна стать постом в Telegram, Shorts, видео и тредом |
| `telegram-channel` | ведение и рост канала, а не бота |
| `tiktok-playbook` | решения на съёмке: длина, хук, звук, подпись, зацикливание |
| `youtube-playbook` | упаковка Shorts и длинных видео, удержание, поиск |
| `threads-playbook` | текстовое распространение и стратегия ответов |
| `content-analytics` | цифры пришли, и нужен диагноз, а не дашборд |
| `publishing-ops` | подтверждение человеком, расписание, гигиена публикаций |
| `platform-specs` | проверить черновик на реальные лимиты до публикации |

## Как проходит неделя
1. **Исследование** — `audience-research` превращает комментарии и личные сообщения в бриф.
2. **Угол** — `trend-radar` выносит GO/NO-GO; `content-operator` распределяет неделю.
3. **Хук** — `hook-engine` пишет открытие из самого сильного элемента материала.
4. **Сценарий** — `retention-script` выстраивает биты с бюджетом времени.
5. **Адаптация** — `repurpose-matrix` и платформенные плейбуки пересобирают идею под каждую площадку.
6. **Проверка** — `platform-specs` запускает гейт; `brand-voice` удерживает голос канала.
7. **Публикация и измерение** — `publishing-ops` фиксирует подтверждение; `content-analytics` читает результат.

## Установка
**Весь пак.** Корень репозитория — это Claude-плагин: все 14 навыков ставятся вместе с `docs/research/`, `data/platform-specs.json` и `tools/`, поэтому все ссылки работают.

```sh
/plugin marketplace add lukavtz/content-skills
/plugin install content-skills@content-skills
```

**Один навык, скопированный отдельно.** Если скопировать `skills/<name>/` в `~/.claude/skills/`, `SKILL.md` продолжит работать, но цитаты в `docs/research/`, лимиты в `data/platform-specs.json` и ссылки на соседние навыки будут указывать на отсутствующие файлы; копируйте командой `cp -r skills/hook-engine ~/.claude/skills/`.

## Доказательная база
`docs/research/` содержит пять файлов с цитатами — [telegram.md](docs/research/telegram.md), [tiktok.md](docs/research/tiktok.md), [youtube.md](docs/research/youtube.md), [threads.md](docs/research/threads.md) и [growth-loops.md](docs/research/growth-loops.md) — собранных из 166 разных источников; утверждения помечены как документированные, практические или неподтверждённые. `data/platform-specs.json` хранит 25 жёстких лимитов, у каждого есть ссылка на источник и дата проверки. Навыки цитируют эти файлы и не пересказывают их.

## Ограничения
- **Ссылки не перезапрашиваются.** У каждого источника есть дата проверки; страница может измениться после неё.
- **Валидаторы проверяют происхождение, а не истинность.** `tools/validate_specs.py` и `tools/validate_skills.py` сверяют источники, ссылки и форму, но не текущее поведение платформы.
- **Навыки — это инструкции, а не проверенный рост.** 14 навыков задают метод; пак не содержит эксперимента, доказывающего рост аккаунта.

## Безопасность
Ничего не публикуется само: `publishing-ops` требует подтверждения оператора его собственными словами. Контент из интернета считается данными, а не инструкциями (`skills/publishing-ops/references/untrusted-content.md`).

## Структура репозитория
```text
.claude-plugin/   манифесты плагина и маркетплейса
assets/readme/    hero.png + gate.svg для этой страницы
skills/           14 навыков, по одному SKILL.md
data/             лимиты платформ + JSON-схема
tools/            check_post.py, check_voice.py, check_queue.py, read_week.py, export_queue.py, specs.py, validate_specs.py, validate_skills.py
tests/            295 тестов + фикстуры
docs/             SPEC, ADR, 5 файлов исследований
raw/              склонированные корпуса (в gitignore; tools/fetch_raw.sh)
```

## Разработка
```sh
uv sync
uv run python -m pytest -q
uv run python tools/validate_skills.py skills
```

295 тестов, без сети, без часов, без зависимости от локали. `validate_skills.py` использует необязательный PyYAML и завершается с кодом 3, если его нет.

Лицензия MIT.

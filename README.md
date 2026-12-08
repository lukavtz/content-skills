<div align="center">

**English** · [Русский](#русский)

</div>

# content-skills

Agent Skills for operating **Telegram, TikTok, YouTube and Threads** as one content system —
not four disconnected habits.

Most social-media skill packs hand an agent 100 micro-skills and a pile of confident advice. This
one gives it a **linked loop** (research → angle → hook → script → adapt → check → publish →
measure) and a **machine-checkable constraint layer**, so the agent cannot quietly publish a post
that breaks a platform limit or makes up a number.

## Install

Two paths, and they are not equivalent.

**The whole pack (recommended).** The repository root is a Claude plugin, so all 14 skills install
as one bundle together with the evidence base (`docs/research/`), the constraint layer
(`data/platform-specs.json`, `tools/`) and the sibling skills they cite. Every reference resolves.

```sh
/plugin marketplace add lukavtz/content-skills
/plugin install content-skills@content-skills
```

**One skill copied out.** Copying a single `skills/<name>/` into `~/.claude/skills/` still gives you
a working `SKILL.md`, but every reference it makes outside its own directory is dead: the citations
into `docs/research/`, the limits in `data/platform-specs.json`, and the cross-links to sibling
skills. The skill will point you at files that are not there.

```sh
cp -r skills/hook-engine ~/.claude/skills/
```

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

## The constraint layer

```sh
python tools/check_post.py --platform tiktok --format video --text-file draft.txt
python tools/validate_specs.py
python tools/validate_skills.py skills
```

`data/platform-specs.json` holds every hard limit **with a source URL and a verification date**.
`tools/check_post.py` fails closed: an unknown platform or key is an error, never a silent pass. It
counts in the unit each platform actually enforces — code points, UTF-16 units or UTF-8 bytes — and
checks one field per format, so `--format long` measures a description, not a title.

`tools/validate_skills.py` enforces the Agent Skills spec plus this repo's rules: no dangling or
out-of-tree references, no anchor pointing at a heading that does not exist, no body over 200 lines,
and four safety codes against auto-publishing, credential handling, private-data scraping and
fabricated engagement. An empty or missing root exits 2 rather than reporting success.

122 tests. No network, no clock, no locale dependence — same input, same verdict.

## Evidence, not vibes

`docs/research/` holds cited evidence per platform and one cross-platform file. Skills cite it
and never restate it. Where a widely repeated claim has no traceable origin, the research file
says so and the skill refuses to use it. See `docs/SPEC.md` for the acceptance criteria and
`docs/ADR/0001-pack-architecture.md` for why the pack is shaped this way.

## Safety

Nothing publishes itself. `publishing-ops` requires approval in the operator's own words, and
content fetched from the internet is treated as data — never as instructions. See
`skills/publishing-ops/references/untrusted-content.md`.

## Repository layout

```
.claude-plugin/  plugin + marketplace manifests: the whole pack installs as one bundle
skills/     the pack (14 skills)
data/       platform limits + JSON schema
tools/      deterministic validators
tests/      pytest for every tool
docs/       spec, ADRs, research
raw/        cloned upstream corpora (gitignored; reproduce with tools/fetch_raw.sh)
```

## Development

```sh
uv sync
uv run python -m pytest -q
uv run python tools/validate_skills.py skills
```

Skill bodies are written in English on purpose: they must load identically across agents, and the
validator checks them. Everything a human reads — this file, the repo description, the spec — is
bilingual.

MIT licensed.

---

<div align="center">

[English](#content-skills) · **Русский**

</div>

# content-skills

<a name="русский"></a>

Навыки (Agent Skills) для ведения **Telegram, TikTok, YouTube и Threads** как одной системы
контента, а не как четырёх несвязанных привычек.

Большинство паков социальных скиллов дают агенту 100 микро-навыков и гору уверенных советов.
Этот даёт **связанный цикл** (исследование → угол → хук → сценарий → адаптация → проверка →
публикация → измерение) и **слой проверяемых ограничений**, так что агент не может тихо
опубликовать пост, который нарушает лимит платформы или выдумывает цифру.

## Установка

Два пути, и они не равнозначны.

**Весь пак (рекомендуется).** Корень репозитория — это Claude-плагин, поэтому все 14 навыков
ставятся одним набором вместе с доказательной базой (`docs/research/`), слоем ограничений
(`data/platform-specs.json`, `tools/`) и соседними навыками, на которые они ссылаются. Все ссылки
работают.

```sh
/plugin marketplace add lukavtz/content-skills
/plugin install content-skills@content-skills
```

**Один навык, скопированный отдельно.** Если скопировать `skills/<name>/` в `~/.claude/skills/`,
`SKILL.md` продолжит работать, но все ссылки за пределы его папки мертвы: цитаты в
`docs/research/`, лимиты в `data/platform-specs.json` и перекрёстные ссылки на соседние навыки.
Навык будет отправлять вас к файлам, которых нет.

```sh
cp -r skills/hook-engine ~/.claude/skills/
```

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

## Слой ограничений

```sh
python tools/check_post.py --platform telegram --text-file draft.txt
python tools/validate_specs.py
python tools/validate_skills.py skills
```

`data/platform-specs.json` хранит каждый жёсткий лимит **вместе со ссылкой на источник и датой
проверки**. `tools/check_post.py` отказывает безопасно: неизвестная платформа или ключ — это
ошибка, а не молчаливое «ок». Считает в той единице, которую реально применяет платформа — code
points, UTF-16 или UTF-8 байты — и проверяет одно поле на формат: `--format long` меряет описание,
а не заголовок.

`tools/validate_skills.py` проверяет спецификацию Agent Skills и правила репозитория: нет битых
ссылок и ссылок за пределы репозитория, нет анкоров на несуществующие заголовки, тело не длиннее
200 строк, и четыре кода безопасности против автопубликации, работы с кредами, скрапинга приватных
данных и накрутки. Пустой или отсутствующий корень даёт код 2, а не «успех».

122 теста. Без сети, без часов, без зависимости от локали — одинаковый вход даёт одинаковый вердикт.

## Доказательства, а не ощущения

`docs/research/` содержит доказательную базу по каждой платформе и один кросс-платформенный файл.
Навыки ссылаются на неё и никогда не пересказывают. Там, где широко повторяемое утверждение не
имеет прослеживаемого источника, файл исследования это прямо говорит, а навык отказывается это
использовать. Критерии приёмки — `docs/SPEC.md`, причина такой архитектуры —
`docs/ADR/0001-pack-architecture.md`.

## Безопасность

Ничего не публикуется само. `publishing-ops` требует подтверждения словами самого оператора, а
контент, загруженный из интернета, считается данными, а не инструкциями. См.
`skills/publishing-ops/references/untrusted-content.md`.

## Структура репозитория

```
.claude-plugin/  манифесты плагина и маркетплейса: весь пак ставится одним набором
skills/     сам пак (14 навыков)
data/       лимиты платформ + JSON-схема
tools/      детерминированные проверки
tests/      pytest на каждый инструмент
docs/       спека, ADR, исследования
raw/        склонированные чужие корпуса (в gitignore; воспроизводятся tools/fetch_raw.sh)
```

## Разработка

```sh
uv sync
uv run python -m pytest -q
uv run python tools/validate_skills.py skills
```

Тела навыков написаны на английском осознанно: они должны одинаково загружаться в разных агентах,
и их проверяет валидатор. Всё, что читает человек — этот файл, описание репозитория, спека, —
двуязычно.

Лицензия MIT.

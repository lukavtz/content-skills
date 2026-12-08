<div align="center">

**English** · [Русский](#русский)

</div>

# SPEC — content-skills v1.1

## Problem

Existing social-skill packs (see `raw/`) are large but platform-siloed and advice-heavy: 106
generic skills, 20 TikTok-specific ones, 18 Telegram bot skills that target **bot developers**,
not channel operators. No pack links a growth loop end to end across Telegram + TikTok + YouTube
+ Threads, and almost none ship a machine-checkable constraint layer.

## Product

One installable pack. An operator agent can run a full week: research → angle → hook → script →
adapt per platform → check constraints → human approval → publish → read metrics → next week.

## Skill inventory (v1, 14)

| # | Skill | Job | Primary output |
|---|---|---|---|
| 1 | `content-operator` | route the pack, own the weekly loop and calendar | decision: which skill, which asset |
| 2 | `brand-voice` | extract + enforce a channel voice from real samples | `voice.md` profile with banned patterns |
| 3 | `audience-research` | who watches, what they say, which pains repeat | audience brief + verbatim language bank |
| 4 | `hook-engine` | the opening that earns the next 3 seconds / the tap | hook block (spoken, on-screen, visual) |
| 5 | `retention-script` | structure that holds to the end | beat sheet with retention targets |
| 6 | `trend-radar` | what is rising now and whether to enter | trend card + latency window + go/no-go |
| 7 | `repurpose-matrix` | one idea → four native formats | per-platform adaptation plan |
| 8 | `telegram-channel` | channel posting, format, growth, monetizable trust | post + cadence plan |
| 9 | `tiktok-playbook` | ranking mechanics → concrete video decisions | shooting brief |
| 10 | `youtube-playbook` | Shorts + long-form: packaging, retention, search | title/thumb/description + beat sheet |
| 11 | `threads-playbook` | text-first distribution, reply strategy | post + reply plan |
| 12 | `content-analytics` | read the numbers, diagnose, decide | diagnosis + next experiment |
| 13 | `publishing-ops` | human-gated approval, scheduling, hygiene | approved queue entry |
| 14 | `platform-specs` | hard limits + `tools/check_post.py` | pass/fail on a draft |

## Executable layer (v1.1)

Five tools turn the prose checks into deterministic gates. `tools/specs.py` is their shared
loader; `validate_specs.py` and `validate_skills.py` continue to enforce the pack itself.

| Tool | Input | Output | Exit |
|---|---|---|---|
| `tools/check_post.py` | `--text-file`, `--duration SECONDS`, `--media-manifest PATH`, `--all` | findings per limit; `--json` | 0 within, 1 violations, 2 unknown platform/format/key or missing duration/media record |
| `tools/check_voice.py` | `--profile voice.md --text-file draft.txt` | findings for C1-C4, C7, C9, C10; `manual: C5, C6`; `--json` | 0 all implemented checks pass, 1 any fail, 2 unreadable or schema-invalid profile |
| `tools/check_queue.py` | `--entry entry.yaml` | findings with field paths; `--json` | 0 valid, 1 invalid, 2 unreadable or bad YAML |
| `tools/read_week.py` | `--metrics week.json [--baseline baseline.json]` | one row per asset flagged `TOO_YOUNG`, `LOW_SAMPLE`, `NO_BASELINE` or `READY`; `--json` | 0 parsed and validated, 2 unreadable/invalid/unknown platform or format |
| `tools/export_queue.py` | `--entry entry.yaml --out DIR` | one Markdown paste checklist per asset; `--json` | 0 written, 2 invalid entry, failed check, or unwritable output |

## Acceptance criteria

**AC1 spec compliance.** Every `skills/*/SKILL.md` parses under a strict YAML loader, `name` equals
its directory, `description` ≤1024 chars, body ≥40 lines, has one H1.

**AC2 no dangling references.** Every relative path mentioned in a body (`references/x.md`,
`../../data/...`) resolves on disk.

**AC3 disclosure.** Each `references/` file is named in the parent body within 2 lines of the
branch that needs it, and is listed under `## References`.

**AC4 sourced platform facts.** `data/platform-specs.json` validates against
`data/platform-specs.schema.json`; every leaf limit has non-empty `source` (http(s) URL or
`docs/research/<file>.md#anchor`). `tools/check_post.py` fails closed on an unknown platform.

**AC5 constraint checking is tested.** For each platform in the spec table, a test asserts one
rejection (over limit) and one acceptance (at limit) using literal expected values, plus a test
that a missing limit raises rather than silently passing.

**AC6 determinism.** `tools/*.py` are stdlib except an optional PyYAML in `validate_skills.py`,
which refuses (exit 3) rather than silently passing when it is absent; no network, no clock, no
locale dependence; same input → same bytes out. Tested with a byte-identical second run where
output is generated.

**AC7 research is cited.** Every file in `docs/research/` has ≥5 distinct source URLs and a
`## Confidence` section separating platform-documented facts from practitioner inference.

**AC8 safety.** No skill instructs automatic publishing, credential handling, private-data
scraping, or fabricated engagement. `tools/validate_skills.py` enforces it with four dedicated
codes (`SAFETY_AUTOPUBLISH`, `SAFETY_CREDENTIALS`, `SAFETY_SCRAPING`, `SAFETY_FAKE_ENGAGEMENT`),
scanned over frontmatter and body, with a line-scoped negation guard so the policy files can say
"never hand over a session cookie" without tripping it.

**AC9 fail closed.** A validator run against a missing or empty root exits 2, never 0. A reference
resolving outside the repository is `DANGLING_REF`. An unimplemented `count` limit exits 2. Approval
requires the approver's own account in a channel where non-approvers cannot post.

**AC10 voice is executable.** `tools/check_voice.py` parses `voice.md` against
`data/voice-profile.schema.json` and exits 0 when every implemented check passes, 1 when any
fails, and 2 when the profile or draft cannot be read or the profile is invalid. C5 (opening move)
and C6 (closing move) remain manual and are reported explicitly as `manual: C5, C6`, never as a
silent pass.

**AC11 one queue schema.** `data/queue-entry.schema.json` is the single canonical field set; both
prose definitions (`skills/publishing-ops/references/queue-entry.md` and
`skills/content-operator/references/weekly-loop.md`) show the same block. `tools/check_queue.py`
exits 0 valid, 1 invalid, 2 unreadable or bad YAML, and `approvals.revision` must equal `revision`.

**AC12 media fails closed.** `tools/check_post.py --duration` and `--media-manifest` exit 2 when
the scope has no record for the requested dimension instead of passing, and `--all` reports every
violation in scope, not only the first.

**AC13 handoff refuses bad entries.** `tools/export_queue.py` exits 2 for an entry with a failed
recorded check or a stale approval revision, and otherwise emits one paste checklist per asset.

## Out of scope (v1)

Instagram/Facebook/LinkedIn/X skills (the `raw/` corpus covers them; the pack links out).
Bot development. Paid ads. Automated posting integrations.

---

<div align="center">

[English](#spec--content-skills-v11) · **Русский**

</div>

# SPEC — content-skills v1.1

<a name="русский"></a>

## Проблема

Существующие паки социальных скиллов (см. `raw/`) большие, но заперты по платформам и полны
советов: 106 общих навыков, 20 специфичных для TikTok, 18 навыков для Telegram-ботов, которые
нацелены на **разработчиков ботов**, а не на операторов каналов. Ни один пак не связывает цикл
роста сквозным образом через Telegram + TikTok + YouTube + Threads, и почти ни один не поставляет
машинно-проверяемый слой ограничений.

## Продукт

Один устанавливаемый пак. Агент-оператор может провести полную неделю: исследование → угол → хук →
сценарий → адаптация под каждую платформу → проверка ограничений → подтверждение человеком →
публикация → чтение метрик → следующая неделя.

## Состав навыков (v1, 14)

| # | Навык | Задача | Основной результат |
|---|---|---|---|
| 1 | `content-operator` | маршрутизировать пак, владеть недельным циклом и календарём | решение: какой навык, какой актив |
| 2 | `brand-voice` | извлечь + удерживать голос канала из реальных примеров | профиль `voice.md` с запрещёнными паттернами |
| 3 | `audience-research` | кто смотрит, что говорит, какие боли повторяются | бриф на аудиторию + дословный банк языка |
| 4 | `hook-engine` | открытие, которое зарабатывает следующие 3 секунды / тап | блок хука (речь, на экране, визуал) |
| 5 | `retention-script` | структура, которая держит до конца | бит-лист с целями удержания |
| 6 | `trend-radar` | что растёт сейчас и стоит ли входить | карточка тренда + окно задержки + go/no-go |
| 7 | `repurpose-matrix` | одна идея → четыре нативных формата | план адаптации под каждую платформу |
| 8 | `telegram-channel` | постинг в канал, формат, рост, монетизируемое доверие | пост + план частоты |
| 9 | `tiktok-playbook` | механика ранжирования → конкретные решения по видео | бриф на съёмку |
| 10 | `youtube-playbook` | Shorts + длинные: упаковка, удержание, поиск | заголовок/превью/описание + бит-лист |
| 11 | `threads-playbook` | текстовое распространение, стратегия ответов | пост + план ответов |
| 12 | `content-analytics` | прочитать цифры, поставить диагноз, решить | диагноз + следующий эксперимент |
| 13 | `publishing-ops` | подтверждение человеком, расписание, гигиена | запись в одобренной очереди |
| 14 | `platform-specs` | жёсткие лимиты + `tools/check_post.py` | pass/fail по черновику |

## Исполняемый слой (v1.1)

Пять инструментов превращают прозаические проверки в детерминированные гейты. `tools/specs.py` —
их общий загрузчик; `validate_specs.py` и `validate_skills.py` продолжают проверять сам пак.

| Инструмент | Вход | Выход | Код выхода |
|---|---|---|---|
| `tools/check_post.py` | `--text-file`, `--duration SECONDS`, `--media-manifest PATH`, `--all` | замечания по каждому лимиту; `--json` | 0 в пределах, 1 нарушения, 2 неизвестная платформа/формат/ключ или нет записи длительности/медиа |
| `tools/check_voice.py` | `--profile voice.md --text-file draft.txt` | результаты C1-C4, C7, C9, C10; `manual: C5, C6`; `--json` | 0 все реализованные проверки проходят, 1 любая не прошла, 2 профиль не читается или не соответствует схеме |
| `tools/check_queue.py` | `--entry entry.yaml` | замечания с путями полей; `--json` | 0 корректна, 1 невалидна, 2 не читается или плохой YAML |
| `tools/read_week.py` | `--metrics week.json [--baseline baseline.json]` | одна строка на актив с флагом `TOO_YOUNG`, `LOW_SAMPLE`, `NO_BASELINE` или `READY`; `--json` | 0 разобрано и провалидировано, 2 не читается/невалидно/неизвестная платформа или формат |
| `tools/export_queue.py` | `--entry entry.yaml --out DIR` | один Markdown чек-лист для вставки на актив; `--json` | 0 записан, 2 невалидная запись, проваленная проверка или недоступный вывод |

## Критерии приёмки

**AC1 соответствие спецификации.** Каждый `skills/*/SKILL.md` парсится строгим YAML-загрузчиком,
`name` совпадает с директорией, `description` ≤1024 символов, тело ≥40 строк, один H1.

**AC2 нет битых ссылок.** Каждый относительный путь, упомянутый в теле (`references/x.md`,
`../../data/...`), разрешается на диске.

**AC3 раскрытие.** Каждый файл в `references/` назван в родительском теле в пределах 2 строк от
ветки, которой он нужен, и перечислен под `## References`.

**AC4 платформенные факты с источником.** `data/platform-specs.json` валидируется по
`data/platform-specs.schema.json`; каждый листовой лимит имеет непустой `source` (http(s)-URL или
`docs/research/<file>.md#anchor`). `tools/check_post.py` отказывает безопасно на неизвестной
платформе.

**AC5 проверка ограничений покрыта тестами.** Для каждой платформы в таблице спеки тест
утверждает одно отклонение (превышение лимита) и одно принятие (на лимите) с литеральными
ожидаемыми значениями, плюс тест, что отсутствующий лимит вызывает ошибку, а не молча проходит.

**AC6 детерминизм.** `tools/*.py` используют только stdlib, кроме опционального PyYAML в
`validate_skills.py`, который при его отсутствии отказывает (exit 3), а не молча проходит
проверку; без сети, без часов, без зависимости от локали; одинаковый вход → одинаковые байты на
выходе. Проверяется повторным побайтно идентичным запуском там, где генерируется вывод.

**AC7 исследование цитируется.** Каждый файл в `docs/research/` имеет ≥5 различных URL источников
и раздел `## Confidence`, отделяющий задокументированные платформой факты от практических
выводов.

**AC8 безопасность.** Ни один навык не предписывает автопубликацию, работу с кредами, скрапинг
приватных данных или выдуманную вовлечённость. `tools/validate_skills.py` обеспечивает это
четырьмя отдельными кодами (`SAFETY_AUTOPUBLISH`, `SAFETY_CREDENTIALS`, `SAFETY_SCRAPING`,
`SAFETY_FAKE_ENGAGEMENT`), сканируемыми по frontmatter и телу, со строчным защитным отрицанием,
чтобы файлы политики могли сказать «никогда не передавайте сессионную cookie», не срабатывая.

**AC9 отказ безопасен.** Запуск валидатора на отсутствующем или пустом корне даёт код 2, никогда
0. Ссылка, разрешающаяся за пределы репозитория, — это `DANGLING_REF`. Не реализованный лимит
`count` даёт код 2. Подтверждение требует собственного аккаунта утверждающего в канале, где
не-утверждающие не могут писать.

**AC10 голос исполняем.** `tools/check_voice.py` разбирает `voice.md` по
`data/voice-profile.schema.json` и выходит с кодом 0, когда проходят все реализованные проверки,
1 — когда любая не прошла, 2 — когда профиль или черновик не читаются либо профиль невалиден.
C5 (открывающий ход) и C6 (закрывающий ход) остаются ручными и явно сообщаются как
`manual: C5, C6`, а не как молчаливый проход.

**AC11 одна схема очереди.** `data/queue-entry.schema.json` — единственный канонический набор
полей; оба прозаических определения (`skills/publishing-ops/references/queue-entry.md` и
`skills/content-operator/references/weekly-loop.md`) показывают один и тот же блок.
`tools/check_queue.py` выходит с кодом 0 при корректной записи, 1 при невалидной, 2 при
нечитаемой или плохом YAML, и `approvals.revision` должен совпадать с `revision`.

**AC12 медиа отказывают безопасно.** `tools/check_post.py --duration` и `--media-manifest`
выходят с кодом 2, когда в области нет записи для запрошенного измерения, вместо прохода, а
`--all` сообщает все нарушения в области, а не только первое.

**AC13 передача отклоняет плохие записи.** `tools/export_queue.py` выходит с кодом 2 для записи
с проваленной записанной проверкой или устаревшей ревизией подтверждения, иначе выдаёт один
чек-лист для вставки на актив.

## Вне рамок (v1)

Навыки для Instagram/Facebook/LinkedIn/X (корпус `raw/` их покрывает; пак даёт ссылки наружу).
Разработка ботов. Платная реклама. Интеграции автопостинга.
<div align="center">

**English** · [Русский](#русский)

</div>

# SPEC — content-skills v1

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

## Out of scope (v1)

Instagram/Facebook/LinkedIn/X skills (the `raw/` corpus covers them; the pack links out).
Bot development. Paid ads. Automated posting integrations.

---

<div align="center">

[English](#spec--content-skills-v1) · **Русский**

</div>

# SPEC — content-skills v1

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

## Вне рамок (v1)

Навыки для Instagram/Facebook/LinkedIn/X (корпус `raw/` их покрывает; пак даёт ссылки наружу).
Разработка ботов. Платная реклама. Интеграции автопостинга.
<div align="center">

**English** · [Русский](#русский)

</div>

# ADR 0002 — the executable layer: five tools, one gate per artifact

**Status:** accepted 2026-12-08

## Context

ADR 0001 put the platform limits in `data/platform-specs.json` and made
`tools/check_post.py` the contract between writing and publishing. That covered text limits, but
the rest of the method still lived as prose a reviewer had to apply by hand:

- `brand-voice` described C1–C10, and nothing failed when a draft broke C2 or used a banned phrase.
- `publishing-ops` described an approval card, but two prose files defined slightly different queue
  fields, and no command compared `approvals.revision` with `revision`.
- `content-analytics` described a closed-week intake, but the numbers were restated by hand and the
  link from `asset_id` back to the approved revision was lost.
- Stage 6 described a handoff, but the operator retyped the approved text into the platform form.

Every one of those is a rule an agent can violate silently. AGENTS.md §5 already says such a rule
must become a check with a test.

## Decision

Add five executable gates, each owning one artifact and one exit-code contract:

1. **`tools/check_voice.py`** — gates a draft against a `voice.md` profile. Implements C1 sentence
   ceiling, C2 median band, C3 short-sentence floor, C4 paragraph ceiling, C7 punctuation budget,
   C9 vocabulary and C10 banned patterns. Exit 0 all pass, 1 any fail, 2 unreadable or
   schema-invalid profile.
2. **`tools/check_queue.py`** — gates the queue entry against
   `data/queue-entry.schema.json` and the rules a schema cannot express: `format` resolves under
   the platform, every `checks.limits[].key` resolves through `tools.specs.limit`, and
   `approvals.revision` equals `revision`. Exit 0 valid, 1 invalid, 2 unreadable or bad YAML.
3. **`tools/check_post.py` (extended)** — gates text *and media*: `--duration` checks the
   `video_seconds` record, `--media-manifest` checks bytes, dimensions, seconds and file counts,
   and `--all` reports every violation in scope. A missing record is exit 2, not a pass.
4. **`tools/read_week.py`** — gates the weekly metrics intake. Validates the panel export, joins
   each row to its `asset_id`, and applies one flag: `TOO_YOUNG`, `LOW_SAMPLE`, `NO_BASELINE` or
   `READY`. It prepares the diagnosis; it never makes one. Exit 0 parsed and validated, 2 invalid
   or unknown input.
5. **`tools/export_queue.py`** — gates the handoff. Re-runs the queue gate, refuses an entry with a
   failed recorded check or a stale approval revision, and otherwise writes one paste checklist per
   asset with the exact approved text and media refs. Exit 0 written, 2 refused or unwritable.

`tools/specs.py` is the shared loader for the five; `validate_specs.py` and `validate_skills.py`
keep enforcing the pack itself.

## What stays manual

The executable layer is deliberately partial:

- **C5 (opening move) and C6 (closing move).** Whether a first line earns the next second is a
  judgement about the material, not a measurable threshold. `check_voice.py` reports them as
  `manual: C5, C6`; a manual result is never rendered as a pass.
- **The revision hash.** The operator computes it from `final_text` plus media refs. The tools
  check its shape (≥8 hex characters) and that the approval carries the same value; they cannot
  know whether the bytes were hashed honestly.
- **Approval authenticity.** A YAML field can record `account_id`, `permalink`, `channel` and
  `words`; only a human can confirm that the named account actually said those words in a channel
  where non-approvers cannot post. `check_queue.py` validates the record, not the person.

## Consequences

- **The gate is testable.** Each tool has a test file and literal fixtures: voice profiles and
  drafts, valid and invalid queue entries, metrics and baseline weeks, export outputs. The suite
  grew from a single checker's tests to a per-tool surface.
- **Fail-closed is uniform.** Unknown platform, format, key, duration or media record is exit 2
  across the layer; no tool falls back to a warning.
- **One schema, two prose views.** `data/queue-entry.schema.json` is canonical; the prose files
  must show the same block, and `test_schema_parity.py` plus the tool keep them honest.
- **Cost: more surface and more fixtures.** Five CLIs need five usage docs, five sets of fixtures
  and a README index. A schema change now touches the JSON Schema, both prose definitions, the
  queue tool and its fixtures. The alternative — prose that silently drifts — costs more.
- **No new authority.** The exporter is a handoff, not an autopublisher: no network, no
  credentials, no scheduling, no post. Publication remains human-gated.

## Rejected alternatives

- **Keep the checks in prose and trust review.** The exact failure this layer exists to stop: two
  queue definitions already diverged in one release, and only a schema comparison found it.
- **One mega-validator.** A single command would couple voice, queue, specs and metrics; a voice
  failure would block a queue check that is unrelated, and the exit code would stop meaning one
  thing.
- **Make `check_voice.py` guess C5/C6.** A heuristic that scores opening moves would be a model
  claim in a deterministic tool, and the false confidence is worse than an explicit manual line.
- **Let the exporter recompute the revision.** Recomputing would let the tool bless an edit the
  human never approved; the revision must stay the operator's assertion, checked for agreement.

---

<div align="center">

[English](#adr-0002--the-executable-layer-five-tools-one-gate-per-artifact) · **Русский**

</div>

# ADR 0002 — исполняемый слой: пять инструментов, один гейт на артефакт

<a name="русский"></a>

**Статус:** принято 2026-12-08

## Контекст

ADR 0001 перенёс платформенные лимиты в `data/platform-specs.json` и сделал
`tools/check_post.py` контрактом между написанием и публикацией. Это покрывало текстовые лимиты,
но остальная часть метода жила прозой, которую ревьюер применял вручную:

- `brand-voice` описывал C1–C10, и ничего не падало, когда черновик нарушал C2 или использовал
  запрещённую фразу.
- `publishing-ops` описывал карточку подтверждения, но два прозаических файла определяли
  немного разные поля очереди, и ни одна команда не сравнивала `approvals.revision` с `revision`.
- `content-analytics` описывал приём закрытой недели, но цифры пересказывались вручную, а связь
  от `asset_id` обратно к одобренной ревизии терялась.
- Стадия 6 описывала передачу, но оператор перенабирал одобренный текст в форму платформы.

Каждое из этого — правило, которое агент может нарушить молча. AGENTS.md §5 уже говорит, что
такое правило должно стать проверкой с тестом.

## Решение

Добавить пять исполняемых гейтов, каждый владеет одним артефактом и одним контрактом кодов
выхода:

1. **`tools/check_voice.py`** — гейт черновика по профилю `voice.md`. Реализует C1 потолок
   предложения, C2 медианный диапазон, C3 минимум коротких предложений, C4 потолок абзаца,
   C7 бюджет пунктуации, C9 словарь и C10 запрещённые паттерны. Код 0 всё проходит, 1 любая
   проверка не прошла, 2 профиль не читается или не соответствует схеме.
2. **`tools/check_queue.py`** — гейт записи очереди по `data/queue-entry.schema.json` и правилам,
   которые схема выразить не может: `format` разрешается под платформой, каждый
   `checks.limits[].key` разрешается через `tools.specs.limit`, а `approvals.revision` равен
   `revision`. Код 0 корректна, 1 невалидна, 2 не читается или плохой YAML.
3. **`tools/check_post.py` (расширен)** — гейт текста *и медиа*: `--duration` проверяет запись
   `video_seconds`, `--media-manifest` проверяет байты, размеры, секунды и число файлов, а
   `--all` сообщает все нарушения в области. Отсутствующая запись — код 2, а не проход.
4. **`tools/read_week.py`** — гейт недельного приёма метрик. Валидирует экспорт панели, соединяет
   каждую строку с её `asset_id` и ставит один флаг: `TOO_YOUNG`, `LOW_SAMPLE`, `NO_BASELINE` или
   `READY`. Он готовит впуск, но никогда не ставит диагноз. Код 0 разобрано и провалидировано,
   2 невалидный или неизвестный вход.
5. **`tools/export_queue.py`** — гейт передачи. Повторно запускает проверку очереди, отклоняет
   запись с проваленной записанной проверкой или устаревшей ревизией подтверждения, иначе пишет
   один чек-лист для вставки на актив с точным одобренным текстом и медиа-ссылками. Код 0
   записан, 2 отклонён или недоступен вывод.

`tools/specs.py` — общий загрузчик этих пяти; `validate_specs.py` и `validate_skills.py`
продолжают проверять сам пак.

## Что остаётся ручным

Исполняемый слой сознательно частичный:

- **C5 (открывающий ход) и C6 (закрывающий ход).** Зарабатывает ли первая строка следующую
  секунду — суждение о материале, а не измеримый порог. `check_voice.py` сообщает их как
  `manual: C5, C6`; ручной результат никогда не выдаётся за проход.
- **Хеш ревизии.** Оператор вычисляет его из `final_text` плюс медиа-ссылок. Инструменты
  проверяют форму (≥8 hex-символов) и что подтверждение несёт то же значение; они не могут знать,
  честно ли захешированы байты.
- **Подлинность подтверждения.** YAML-поле может записать `account_id`, `permalink`, `channel` и
  `words`; только человек может подтвердить, что названный аккаунт действительно сказал эти слова
  в канале, где не-утверждающие не могут писать. `check_queue.py` проверяет запись, а не человека.

## Последствия

- **Гейт проверяем.** У каждого инструмента есть файл тестов и литеральные фикстуры: профили
  голоса и черновики, корректные и некорректные записи очереди, недели метрик и базовые линии,
  выходы экспорта. Набор вырос с тестов одного чекера до поверхности на каждый инструмент.
- **Отказ безопасен единообразно.** Неизвестная платформа, формат, ключ, длительность или запись
  медиа — код 2 во всём слое; ни один инструмент не откатывается к предупреждению.
- **Одна схема, два прозаических вида.** `data/queue-entry.schema.json` каноничен; прозаические
  файлы должны показывать тот же блок, а `test_schema_parity.py` и инструмент держат их честными.
- **Цена: больше поверхности и фикстур.** Пять CLI требуют пяти описаний использования, пяти
  наборов фикстур и индекса в README. Изменение схемы теперь затрагивает JSON Schema, оба
  прозаических определения, инструмент очереди и его фикстуры. Альтернатива — проза, которая тихо
  расходится, — стоит дороже.
- **Новых полномочий нет.** Экспортёр — передача, а не автопубликатор: без сети, без кредов, без
  расписания, без поста. Публикация остаётся под контролем человека.

## Отклонённые альтернативы

- **Оставить проверки прозой и доверять ревью.** Именно тот отказ, ради которого существует этот
  слой: два определения очереди уже разошлись за один релиз, и только сравнение схем это нашло.
- **Один мега-валидатор.** Единая команда связала бы голос, очередь, спеки и метрики; провал
  голоса блокировал бы несвязанную проверку очереди, а код выхода перестал бы значить одно.
- **Заставить `check_voice.py` угадывать C5/C6.** Эвристика, оценивающая открывающие ходы, была бы
  утверждением модели в детерминированном инструменте, и ложная уверенность хуже явной ручной
  строки.
- **Позволить экспортёру пересчитывать ревизию.** Пересчёт позволил бы инструменту благословить
  правку, которую человек не одобрял; ревизия должна оставаться утверждением оператора, проверяемым
  на совпадение.

<div align="center">

**English** · [Русский](#русский)

</div>

# ADR 0001 — one linked pack, platform facts in data, checks in tools

**Status:** accepted 2026-12-07

## Context

`raw/` holds 9 upstream packs (190 SKILL.md files). Three shapes exist:

- **Breadth packs** (`social-media-skills/skills`, 106 skills): strong cross-platform coverage,
  1 skill per micro-task, heavy inter-skill referencing, no executable layer.
- **Platform packs** (`sergebulaev/tiktok-skills`, `linkedin-skills`): best-in-class frontmatter
  discipline, `references/` split (voice rules, algorithm heuristics, untrusted-content policy),
  Python validators, eval harness. This is the quality bar.
- **Bot packs** (`Aztech-1729/telegram-skills`): 21 skills for bot *developers*. Zero overlap with
  channel *operators*. Named `telegram-` but useless for growth.

Reuse verdict: copy the **structural discipline** of the sergebulaev packs (frontmatter validator,
references split, approval gate, untrusted-content rule), not their prose. Do not vendor code —
their libs depend on Apify/Publora/Pixfaro SaaS credentials we do not have.

## Decision

1. **14 skills in one pack**, cut by *decision the operator must make*, not by platform feature.
   Micro-skills ("caption-writer", "hashtag-strategy") are merged into the skill that owns the
   output, because a separate skill per artefact multiplies dispatch errors without adding
   knowledge.
2. **Platform limits live in `data/platform-specs.json`, not in prose.** Prose limits rot silently;
   a JSON record with a `source` URL can be re-verified and diffed.
3. **`tools/check_post.py` is the contract between writing and publishing.** It is deliberately
   dumb: table lookup, no model calls.
4. **`raw/` is gitignored, pinned by `data/upstream-sources.json`.** Committing 34MB of third-party
   MIT/unknown-licensed repos into our history is unreviewable and license-risky; the lockfile
   plus `tools/fetch_raw.sh` reproduces the exact corpus.

## Consequences

- Updating a platform limit = one JSON edit + one test edit. No prose hunting.
- The pack cannot drift into "advice that sounds right": unsourced numbers fail AC4.
- Fewer, deeper skills mean a wrong route costs more — mitigated by `content-operator` owning the
  router table and by each skill's description carrying its own triggers.
- If a platform changes ranking mechanics, only the matching `docs/research/` file and the
  platform skill need editing; the foundation skills stay put.

## Rejected alternatives

- **Vendoring all 190 upstream skills** — duplicates, contradictions, 4 different house styles,
  and no single owner. Install cost > value.
- **One skill per platform feature (106-skill shape)** — dispatch ambiguity; agents pick the
  wrong micro-skill and produce a fragment.
- **All-in-one 2000-line mega skill** — context load every turn, no progressive disclosure.

---

<div align="center">

[English](#adr-0001--one-linked-pack-platform-facts-in-data-checks-in-tools) · **Русский**

</div>

# ADR 0001 — один связанный пак, факты платформ в data, проверки в tools

<a name="русский"></a>

**Статус:** принято 2026-12-07

## Контекст

`raw/` хранит 9 апстрим-паков (190 файлов SKILL.md). Существуют три формы:

- **Паки широты** (`social-media-skills/skills`, 106 навыков): сильное кросс-платформенное
  покрытие, 1 навык на микро-задачу, тяжёлые перекрёстные ссылки между навыками, нет исполняемого
  слоя.
- **Платформенные паки** (`sergebulaev/tiktok-skills`, `linkedin-skills`): эталонная дисциплина
  frontmatter, разделение `references/` (правила голоса, эвристики алгоритма, политика
  недоверенного контента), Python-валидаторы, eval-харнесс. Это планка качества.
- **Паки ботов** (`Aztech-1729/telegram-skills`): 21 навык для *разработчиков* ботов. Ноль
  пересечения с *операторами* каналов. Названы `telegram-`, но бесполезны для роста.

Вердикт по переиспользованию: копировать **структурную дисциплину** паков sergebulaev (валидатор
frontmatter, разделение references, гейт подтверждения, правило недоверенного контента), а не их
текст. Не вендорить код — их библиотеки зависят от SaaS-кредов Apify/Publora/Pixfaro, которых у
нас нет.

## Решение

1. **14 навыков в одном паке**, нарезанных по *решению, которое должен принять оператор*, а не по
   функции платформы. Микро-навыки («caption-writer», «hashtag-strategy») слиты в навык, который
   владеет результатом, потому что отдельный навык на артефакт умножает ошибки диспетчеризации,
   не добавляя знания.
2. **Платформенные лимиты живут в `data/platform-specs.json`, а не в прозе.** Прозаические лимиты
   тихо гниют; JSON-запись с URL `source` можно перепроверить и сравнить диффом.
3. **`tools/check_post.py` — контракт между написанием и публикацией.** Он сознательно туп: поиск
   по таблице, без вызовов модели.
4. **`raw/` в gitignore, закреплён `data/upstream-sources.json`.** Коммитить 34MB сторонних
   репозиториев с лицензиями MIT/unknown в нашу историю — необозримо и рискованно по лицензиям;
   lockfile плюс `tools/fetch_raw.sh` воспроизводят точный корпус.

## Последствия

- Обновить платформенный лимит = одна правка JSON + одна правка теста. Никакой охоты по прозе.
- Пак не может сползти в «советы, которые звучат верно»: неподкреплённые числа проваливают AC4.
- Меньше, но глубже навыков — неверный маршрут стоит дороже; это смягчается тем, что
  `content-operator` владеет таблицей маршрутов, а описание каждого навыка несёт свои триггеры.
- Если платформа меняет механику ранжирования, править нужно только соответствующий файл
  `docs/research/` и платформенный навык; фундаментальные навыки остаются на месте.

## Отклонённые альтернативы

- **Вендорить все 190 апстрим-навыков** — дубли, противоречия, 4 разных домашних стиля и ни
  одного владельца. Стоимость установки > ценности.
- **Один навык на функцию платформы (форма на 106 навыков)** — двусмысленность диспетчеризации;
  агенты выбирают не тот микро-навык и выдают фрагмент.
- **Мега-навык на 2000 строк всё-в-одном** — загрузка контекста каждый ход, без прогрессивного
  раскрытия.
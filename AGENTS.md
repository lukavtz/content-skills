<div align="center">

**English** · [Русский](#русский)

</div>

# CONTENT-SKILLS — agent contract

Agent Skills pack for social content operators: **Telegram, TikTok, YouTube, Threads**.
Optimized for one outcome: more qualified views, followers, saves, shares per hour of work.

## Layout

```
skills/<name>/SKILL.md        the pack (14 skills, one dir each)
skills/<name>/references/*.md disclosed reference, reached from SKILL.md
data/platform-specs.json      hard platform limits, every value with a source URL
data/*.schema.json            platform-specs, voice-profile, queue-entry, metrics schemas
tools/                        8 deterministic tools, specs loader included (index: README.md#checks)
assets/readme/                generated hero, gate diagram, social card
tests/                        pytest, covers every tool behaviour
docs/SPEC.md                  what the pack must deliver (SDD acceptance criteria)
docs/research/*.md            evidence base, cited; skills cite it, never restate it
raw/                          cloned upstream corpora (gitignored, see data/upstream-sources.json)
```

## Non-negotiables

1. **Agent Skills spec** (`https://agentskills.io/specification`): frontmatter `name` == directory
   name, `^[a-z0-9]+(-[a-z0-9]+)*$`, ≤64 chars. `description` ≤1024 chars, states what + when.
2. **Evidence or nothing.** Every platform claim (ranking signal, limit, cadence) carries either a
   `source` field in `data/platform-specs.json` or a citation in `docs/research/`. Unsourced
   claims are deleted, not softened.
3. **No template bait.** No "10 hooks that always go viral". Hooks are derived from the content's
   own strongest element (see `skills/hook-engine/`).
4. **Progressive disclosure.** Body after frontmatter ≤200 lines. Anything branch-specific moves to
   `references/` and is named in one line from the body.
5. **Deterministic over advice.** A rule the agent can violate silently must become a check in
   `tools/` with a test in `tests/`.
6. **Safety.** Never auto-publish. Publication is a human-gated step (`skills/publishing-ops/`).
   No scraping private data, no impersonation, no fabricated statistics, no unlicensed media.
7. **Language.** Skill bodies in English (portable across agents). User-facing examples may be
   Russian where the platform audience is Russian.

## Definition of done for any skill

- [ ] `python tools/validate_skills.py` passes with zero findings
- [ ] every relative path named in the body exists
- [ ] `## References` section lists each disclosed file with the branch that reaches it
- [ ] one worked example, concrete numbers where the platform has them
- [ ] `python -m pytest -q` green

## Commands

```sh
uv run --with pyyaml --with pytest python -m pytest -q
python tools/validate_skills.py skills
python tools/check_post.py --platform telegram --text-file draft.txt
```

---

<div align="center">

[English](#content-skills--agent-contract) · **Русский**

</div>

# CONTENT-SKILLS — контракт агента

<a name="русский"></a>

Пак навыков (Agent Skills) для операторов контента: **Telegram, TikTok, YouTube, Threads**.
Оптимизирован под один результат: больше качественных просмотров, подписчиков, сохранений и
репостов на час работы.

## Структура

```
skills/<name>/SKILL.md        пак (14 навыков, по одной директории)
skills/<name>/references/*.md раскрываемый справочник, доступен из SKILL.md
data/platform-specs.json      жёсткие лимиты платформ, у каждого значения URL источника
data/*.schema.json            схемы platform-specs, voice-profile, queue-entry, metrics
tools/                        8 детерминированных инструментов, включая specs-загрузчик (индекс: README.md#checks)
assets/readme/                сгенерированные hero, схема gate, социальная карточка
tests/                        pytest, покрывает поведение каждого инструмента
docs/SPEC.md                  что пак должен поставлять (критерии приёмки SDD)
docs/research/*.md            доказательная база с цитатами; навыки цитируют, не пересказывают
raw/                          склонированные корпуса (в gitignore, см. data/upstream-sources.json)
```

## Не подлежит обсуждению

1. **Спецификация Agent Skills** (`https://agentskills.io/specification`): frontmatter `name` ==
   имя директории, `^[a-z0-9]+(-[a-z0-9]+)*$`, ≤64 символов. `description` ≤1024 символов,
   говорит что + когда.
2. **Доказательства или ничего.** Каждое утверждение о платформе (сигнал ранжирования, лимит,
   частота) несёт либо поле `source` в `data/platform-specs.json`, либо цитату в
   `docs/research/`. Неподкреплённые утверждения удаляются, а не смягчаются.
3. **Без приманок-шаблонов.** Никаких «10 хуков, которые всегда вирусятся». Хуки выводятся из
   самого сильного элемента контента (см. `skills/hook-engine/`).
4. **Прогрессивное раскрытие.** Тело после frontmatter ≤200 строк. Всё ветко-специфичное переезжает в
   `references/` и упоминается одной строкой из тела.
5. **Детерминизм важнее советов.** Правило, которое агент может тихо нарушить, должно стать
   проверкой в `tools/` с тестом в `tests/`.
6. **Безопасность.** Никогда не публиковать автоматически. Публикация — шаг с подтверждением
   человека (`skills/publishing-ops/`). Никакого скрапинга приватных данных, выдачи себя за
   других, выдуманной статистики, нелицензионных медиа.
7. **Язык.** Тела навыков на английском (переносимость между агентами). Примеры для пользователя
   могут быть на русском, если аудитория платформы русскоязычная.

## Определение готовности для любого навыка

- [ ] `python tools/validate_skills.py` проходит без замечаний
- [ ] каждый относительный путь, названный в теле, существует
- [ ] раздел `## References` перечисляет каждый раскрываемый файл с веткой, которая его достигает
- [ ] один разобранный пример, с конкретными числами там, где они есть у платформы
- [ ] `python -m pytest -q` зелёный

## Команды

```sh
uv run --with pyyaml --with pytest python -m pytest -q
python tools/validate_skills.py skills
python tools/check_post.py --platform telegram --text-file draft.txt
```
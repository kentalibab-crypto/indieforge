---
name: obsidian-session-logger
description: Auto-write a structured session log to Obsidian Sessions/ folder at the end of any meaningful work session. Captures what was done, decisions made, blockers, links to artifacts. Replaces "I'll remember it" with searchable history. Use after completing any client task, debug session, or strategic decision.
when_to_use: After finishing a coherent piece of work — task done, bug fixed, deploy shipped, architectural decision taken, client meeting concluded. Also at end-of-day if you've been working on multiple things.
---

# Obsidian Session Logger

Memory is the difference between a $30/h freelancer and a $100/h consultant. The $100/h person remembers what they did 6 months ago and can quote past decisions. The $30/h person re-debugs the same issue twice.

This skill makes session logging frictionless so you actually do it.

## The structure

Every session log is a markdown file at `D:/<vault>/Sessions/YYYY-MM-DD - <short-topic>.md` with this frontmatter:

```markdown
---
date: 2026-05-02
project: <project-slug>
status: in-progress | done | blocked
---

# <Session title>

## Що зроблено

- Concrete bullet of action 1
- Concrete bullet of action 2

## Рішення

- Architectural/strategic choices made and the reasoning

## Блокери / наступні кроки

- What's pending, where we stopped, what to pick up next session

## Посилання

- [[Projects/<project>]]
- File paths, git commits, PRs, deploy logs, screenshots
```

## How Claude should use this

At the end of any session — when the user says any of:
- "save the session"
- "/done" or "/session"
- "wrap up"
- "let's finish for today"

— Generate the session log automatically:

1. Identify the project(s) touched (from conversation context + memory + recent file edits)
2. List concrete actions taken (read git log, file diffs, deploy logs)
3. Extract decisions from the conversation (look for: "chose X because", "going with Y", "decided to")
4. Identify blockers (look for: "waiting for", "can't proceed until", "TODO")
5. Collect links (file paths, URLs, commit hashes mentioned)
6. Write the file
7. Update `MEMORY.md` index if it's a major session worth surfacing

## Triggering criteria (auto)

Session is "meaningful" if any of:
- Code was committed or deployed
- A non-trivial decision was made (>5 messages of discussion)
- A new project was started
- A bug was investigated and fixed
- A client interaction generated a follow-up action
- 30+ minutes of work happened

If none of these — don't write. Skip the log. Better silence than noise.

## Auto-fields

The skill fills in:
- `date` — today
- `project` — guessed from conversation, asks if ambiguous
- `status` — `done` if user says "done/finished/shipped", `blocked` if waiting for something, `in-progress` otherwise

## Per-project intelligence

The skill reads `D:/<vault>/Projects/<project>.md` to understand context. If a session relates to a project not in `Projects/`, it asks: "Should I create `Projects/<name>.md` for this client?"

## Real example output

```markdown
---
date: 2026-05-02
project: DevinIT-Denis
status: blocked
---

# Legion action-block fix v8 deployed, Денис призупинив проект

## Що зроблено
- Виправила action-block grid-column 1/-1 на всіх viewport 1024+
- Зняла max-width cap 30.5rem на preview/info — info+preview ділять блок 50/50
- Деплой v8 на legion.devinit.site (legion-fixes.css 46442B, legion-fixes.php 11911B)
- Верифіковано на 1024/1280/1440/1880 — block centered, кнопка під хлопчиком вбік

## Рішення
- Refactor: видалила старий "button absolute centered" фікс — він суперечив Фігмі
- Залишила Pure CSS approach (без JS swap для image) — image вже коректний boy.png в WP admin

## Блокери
- Денис написав о 10:55: "немає стабільної комунікації, прошу не виконувати задач". Чекаємо його "подальші дії".

## Посилання
- D:/main/Project/Free/DevinIT/legion_doop_20_04/legion-fixes.css
- TG draft: D:/main/Project/Free/Denis/tg-draft-2026-05-01-action-block-cc-section.txt
- Deploy: deploy-css-php.py output
- [[Projects/DevinIT-Denis]]
- [[Sessions/2026-04-28 - HANDOFF до нового чату]]
```

## What NOT to put in session logs

- Code that's already in the repo (git is the truth)
- Trivial mechanics ("ran command X")
- Personal feelings ("frustrated with this client")
- Sensitive data (API keys, passwords, full names of internal stakeholders without consent)

Stick to: decisions, blockers, what to pick up next.

## Why this matters compounding

After 6 months of disciplined logging:
- Search "Legion" → see every session, every decision, every blocker
- Onboard a collaborator → point them at the Sessions/ folder
- Quote yourself in a proposal: "Last project of this type took N days, with these specific blockers..."
- Pricing leverage: data > vibes when negotiating rate increase

## Schema reminder

The session log is for **decisions and blockers**, not for narration. If a future-you can't reconstruct what to do next from reading the log — it's not a useful log.

Test: read a 6-week-old session log. Can you continue the work without re-investigating? If yes — log was good. If no — log was decoration.

## Companion skills

Pairs well with:
- `obsidian-vault` (Matt Pocock's, free) — search/cross-link existing notes
- `pre-delivery-checklist` — guarantees session ends on a verifiable state
- `tg-daily-digest` — feeds tomorrow's morning brief

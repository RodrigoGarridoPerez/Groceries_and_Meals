# Lab Journal — Groceries & Meals Project

A running log of changes, decisions, and progress. Each entry: date/time, what changed, why.

---

### 2026-07-31 — Project kickoff

- Defined project goal: build a database-backed system to track pantry
  items, grocery lists, meal plans, and recipes, eventually computing exact
  shopping-list quantities from a meal plan while minimizing food waste.
- Decided on learning path: SQL/database fundamentals first (using Python's
  built-in `sqlite3`, no ORM yet), then core logic, then web recipe
  fetching, then GUI, with ML deferred indefinitely (likely unnecessary).
- Started schema design. First table drafted: `ingredients`, holding a
  canonical name, a `base_unit` (g or ml) and an optional
  `density_g_per_ml` for volume↔weight conversion.
- Started `lecture_notes.tex` (LaTeX) as a running reference of concepts
  explained along the way, and this file as the project's lab journal.
- Tooling: moving from Spyder to VS Code as primary editor, and setting up
  Git/GitHub workflow through VS Code.

---

<!-- Add new entries above this line, most recent last, or reverse the order
     if you prefer newest-first — just stay consistent. -->

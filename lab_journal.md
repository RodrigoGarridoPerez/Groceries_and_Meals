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

### 2026-07-31 — VS Code, Git, and LaTeX toolchain setup

**What we did:**
- Set up the local repo at `C:\Groceries_and_Meals`, fixing an initial
  double-nested clone folder issue.
- Resolved VS Code "Restricted Mode" by trusting the workspace.
- Copied `lecture_notes.tex` and `lab_journal.md` into the repo.
- Diagnosed and fixed a broken terminal key-chord state (`Escape` clears
  a pending chord).
- Installed the **LaTeX Workshop** extension in VS Code to get an
  Overleaf-style in-editor PDF preview.
- Hit a `latexmk` failure (missing Perl); chose to configure a custom
  `pdflatex`-only build recipe in `settings.json` instead of installing
  Perl, since MiKTeX's `pdflatex` was already confirmed working standalone.
- Fixed an invalid `settings.json` (multiple top-level objects instead of
  one) that was silently causing all custom settings to be ignored.
- Configured `outDir` **and** the `-output-directory` `pdflatex` flag
  (both needed) so all LaTeX build artifacts (`.aux`, `.log`,
  `.synctex.gz`, `.pdf`, etc.) are generated inside a `build/` subfolder
  instead of littering the repo root.
- Created `.gitignore`, ignoring `build/` and common LaTeX byproduct
  extensions, so build artifacts never get tracked or pushed.
- Learned the staging → commit → push model, and used explicit
  `git add <file>` (not `git add .`) as a deliberate habit.
- Committed and pushed `.gitignore`, `lab_journal.md`, and
  `lecture_notes.tex` to GitHub (`Groceries_and_Meals` repo) successfully.
- Saw (and understood as harmless) an LF/CRLF line-ending conversion
  warning from Git on Windows.

**Why:**
- Establishing a clean, reproducible toolchain (VS Code + Git + LaTeX)
  now avoids friction later, and doubles as the first hands-on lesson in
  professional dev practices (deliberate staging, ignoring generated
  files, clear commit messages) rather than picking these up ad hoc.

**Project overview as of now:**
- Goal: a database-backed app to manage pantry inventory, grocery lists,
  meal plans, and recipes, eventually auto-generating shopping lists from
  a meal plan while minimizing food waste. Long-term stretch: pulling
  recipes from the internet; ML explicitly deferred/likely unnecessary.
- Repo `Groceries_and_Meals` on GitHub, tracked via VS Code's Git tools.
- Schema design started: `ingredients` table drafted (canonical name,
  `base_unit`, optional `density_g_per_ml` for unit conversion). No other
  tables yet.
- No Python code written yet. No GUI. No recipe-fetching yet.

**Next steps:**
- User to write the next table (`recipes`) themselves as a learning
  exercise, with review/guidance.
- Then design `items` (pantry), `meal_plans`, and the ingredient-matching
  quantity logic.
- Set up a Python virtual environment and `sqlite3` basics once schema is
  further along.
- Continue reinforcing Git practices (small focused commits, clear
  messages) as new files are added.

<!-- Add new entries above this line, most recent last, or reverse the order
     if you prefer newest-first — just stay consistent. -->

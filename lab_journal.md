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

---

### 2026-08-03 — First Python/SQLite code: `ingredients`, `recipes`, `recipe_ingredients`

**What we did:**

- Decided to write SQL inside Python via the built-in `sqlite3` module
(rather than DB Browser or the CLI), since this is closer to how the
real app will eventually work.
- Reorganized the repo: created a `src/` folder (via `git add`, since the
file was newly created rather than moved) and a `data/` folder, formally
separating **code** (version-controlled, in `src/`) from **generated
data** (`data/groceries.db`, gitignored). Added `data/*.db` to
`.gitignore`.
- Wrote `src/db_setup.py`, implementing the connect → cursor → execute →
commit → close model:
  - Connects to `../data/groceries.db`.
  - Enables foreign key enforcement with
    `conn.execute("PRAGMA foreign_keys = ON")` (off by default in SQLite
    for backward compatibility).
  - Creates `ingredients` (`id`, `name`, `base_unit`,
    `density_g_per_ml`), unchanged from the original draft.
  - Creates `recipes` (`id`, `name`, `instructions`, `servings`) —
    `name` deliberately **not** marked `UNIQUE`, since two different
    recipes (e.g. user's own vs. one pulled from the web) may
    legitimately share a name.
  - Creates `recipe_ingredients`, the project's first junction/linking
    table, modeling the many-to-many relationship between recipes and
    ingredients: `recipe_id`, `ingredient_id` (both `FOREIGN KEY`s),
    `quantity`, `unit` (as used in that recipe, distinct from the
    ingredient's `base_unit`), `is_main` (INTEGER 0/1, default 1),
    and `notes` (optional, e.g. distinguishing "for sauce" vs.
    "for topping" when the same ingredient appears twice in one recipe
    at different quantities).
- Verified all three tables via both the `sqlite_master` check from
Python and a visual check in DB Browser for SQLite.
- Committed and pushed the empty `src/db_setup.py` file, then the
`.gitignore` update, then the three-table schema, as separate commits.

**Why:**

- Normalization: macros (calories, protein, etc.) will live on
`ingredients`, not `recipes`, so each fact is stored once and a recipe's
totals/breakdown-by-ingredient can be derived rather than duplicated and
manually kept in sync.
- Main/secondary ingredient classification and per-recipe unit/quantity
are properties of an ingredient's *role in a specific recipe*, not of
the ingredient or recipe alone — hence they belong on the junction
table, not on `ingredients` or `recipes`.
- Code/data separation and reproducibility (regenerate `groceries.db`
from `db_setup.py` rather than committing the database file itself)
mirror standard practice in industries the user is interested in
(e.g. quantitative finance), not just convenience for this toy project.

**Project overview as of now:**

- Repo structure: `src/db_setup.py` (code, tracked), `data/groceries.db`
(generated, gitignored), plus `.gitignore`, `README.md`,
`lab_journal.md`, `lecture_notes.tex` at the root.
- Database has three working, verified tables: `ingredients`, `recipes`,
`recipe_ingredients` (junction table with foreign keys enforced).
- No `items` (pantry) or `meal_plans` tables yet. No pandas yet. No OOP
yet. No GUI. No recipe-fetching from the web yet.

**Deferred / future features discussed (not yet designed or built):**

- Ingredient substitutes (e.g. red vs. white onion, fresh vs. canned
tomatoes) — likely its own linking table (`ingredient_substitutes`)
pairing interchangeable ingredients.
- Pantry-based recipe suggestions that tolerate missing *secondary*
ingredients (e.g. a missing spice) but respect missing *main* ones —
depends on the `is_main` classification above.
- Bulk/large-scale assignment of `is_main` when importing many recipes
at once: proposed approach is a one-time LLM-assisted classification
pass at import time, with manual classification for hand-added recipes.
- Favorites: not a single boolean flag, but user-defined lists
(Google-Maps-style "save to a list"), implemented as its own
`lists` / `list_recipes` junction-table pair, with a default
"Favorites" list a heart-button UI shortcut adds to, while still
allowing adding a recipe to other custom lists.
- Meal plan UI concept: a weekly calendar view, with recipes assigned
into lunch/dinner slots per day.
- Recipe search bar (implies `recipes`/`ingredients` should stay easy
to query/filter as the dataset grows).
- Revisit `db_setup.py`'s use of a relative path (`../data/groceries.db`)
— works now, but is fragile depending on the working directory the
script is run from; consider a more robust approach (e.g. building
paths relative to the script's own location via `pathlib`) once this
becomes a real problem.

**Next steps:**

- Design and add `items` (pantry inventory) and `meal_plans` tables.
- Begin weaving in pandas (e.g. reading a table into a DataFrame) once
there's real data to work with.
- Begin weaving in OOP concepts (e.g. modeling `Ingredient`/`Recipe` as
classes) alongside continued SQL/Python/Git work.
- Continue the established rhythm: user attempts each new table/design
independently first, with review and guidance from there.

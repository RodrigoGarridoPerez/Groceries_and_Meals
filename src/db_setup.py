import sqlite3  

conn=sqlite3.connect('../data/groceries.db')

conn.execute("PRAGMA foreign_keys = ON") #this activates foreign key enforcement, which is off by default.

cur=conn.cursor()

cur.execute("""
    CREATE TABLE IF NOT EXISTS ingredients(
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE,
    base_unit TEXT NOT NULL,
    density_g_per_ml REAL
    )
""")

cur.execute("""
    CREATE TABLE IF NOT EXISTS recipes(
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    instructions TEXT NOT NULL,
    servings INTEGER NOT NULL
    )
""")

cur.execute("""
    CREATE TABLE IF NOT EXISTS recipe_ingredients(
    id INTEGER PRIMARY KEY,
    recipe_id INTEGER NOT NULL,
    ingredient_id INTEGER NOT NULL,
    quantity REAL NOT NULL,
    unit TEXT NOT NULL,
    is_main INTEGER NOT NULL DEFAULT 1,
    notes TEXT,
    FOREIGN KEY (recipe_id) REFERENCES recipes(id),
    FOREIGN KEY (ingredient_id) REFERENCES ingredients(id)
    )
""")

cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
print(cur.fetchall())

conn.commit()
conn.close()

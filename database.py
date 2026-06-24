import sqlite3

def create_database():

    conn = sqlite3.connect("recipes.db")

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS recipes(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ingredients TEXT,
        recipe TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_recipe(ingredients, recipe):

    conn = sqlite3.connect("recipes.db")

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO recipes(ingredients, recipe)
        VALUES (?, ?)
        """,
        (ingredients, recipe)
    )

    conn.commit()
    conn.close()
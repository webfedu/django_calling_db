import sqlite3
import os

# Get the script directory path.
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
print(BASE_DIR)

# Path to the database.
db_path = os.path.join(BASE_DIR, "db.sqlite3")

# Values to replace.
bad_values = ["Аа", "-", "- -", "--", "0", "0 0", "", "- --"]

# Connect to the database.
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Replace values.
cursor.execute(
    f"""
    UPDATE calling_app_contactperson
    SET full_name = 'Офіс'
    WHERE full_name IN ({','.join('?'*len(bad_values))})
    """,
    bad_values
)

print(f"Оновлено рядків: {cursor.rowcount}")

conn.commit()
conn.close()

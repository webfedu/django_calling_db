import os
import subprocess
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(BASE_DIR)

DB_FILE = "db.sqlite3"
APPS = ["calling_app"]

# Delete the database.
if os.path.exists(DB_FILE):
    os.remove(DB_FILE)

# Delete the old migrations.
for app in APPS:
    migrations_path = os.path.join(app, "migrations")
    if os.path.exists(migrations_path):
        for file in os.listdir(migrations_path):
            if file != "__init__.py" and file.endswith(".py"):
                os.remove(os.path.join(migrations_path, file))

# Use the Python executable from the active environment.
PYTHON_EXE = sys.executable  # Use the currently active Python executable.

# Create new migrations.
subprocess.run([PYTHON_EXE, "manage.py", "makemigrations"])

# Apply migrations.
subprocess.run([PYTHON_EXE, "manage.py", "migrate"])

print("Скидання бази завершено!")

# Django CallingDB

A Django web application for managing companies, contacts, and calls.

## Features

- Browse, search, filter, and sort companies.
- Manage company contacts, phone numbers, and email addresses.
- Record calls and schedule follow-up calls.
- Group companies into holdings and explore related companies.
- Store region, district, warehouse, and stock information.

## Project structure

```text
calling_db/
├── calling_app/       # Main Django application
├── calling_db/        # Project settings and URL configuration
├── scripts/           # Data and maintenance scripts
├── manage.py          # Django management utility
└── requirements.txt   # Python dependencies
```

## Setup

1. Clone the repository and enter its directory:

   ```powershell
   git clone https://github.com/webfedu/django_calling_db.git
   cd django_calling_db
   ```

2. Create and activate a virtual environment:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. Install the declared dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

4. Configure the MySQL connection in a `.env` file using `DB_NAME`, `DB_USER`,
   `DB_PASSWORD`, `DB_HOST`, and `DB_PORT`.

5. Apply migrations, create an administrator account, and start the development
   server:

   ```powershell
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py runserver
   ```

   Open <http://127.0.0.1:8000/> in a browser.

The project uses Django 5.2.5 and is intended for Python 3.11 or later. The
database backend is MySQL, as configured in `calling_db/settings.py`.

**Dependency note:** `requirements.txt` currently omits packages used by the
project, including `python-dotenv`, the MySQL driver, and `openpyxl`. Add them
to the dependency manifest before relying on a fresh environment setup; this is
tracked in the development roadmap.

## Tests

Run the Django test suite after configuring the database:

```powershell
python manage.py test
```

## Documentation

- [Development roadmap](DEVELOPMENT.md)
- [Ukrainian README](README.uk.md)
- [Ukrainian development roadmap](DEVELOPMENT.uk.md)

## License

MIT (as stated in the original project README).

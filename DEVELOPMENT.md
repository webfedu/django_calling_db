# Development Roadmap

This document outlines recommended development phases for Django CallingDB. The
order reflects priorities, not delivery dates.

## Current functionality

- Company, contact, phone, and email management.
- Call history and follow-up call scheduling.
- Company holdings and related-company lookup.
- Region, district, warehouse, and stock information.
- Company search, filtering, and sorting.

## Development priorities

### 1. Reliable configuration and setup

- Read the secret key, DEBUG mode, and allowed hosts from environment variables;
  do not use development values in production.
- Align `requirements.txt` with project imports and settings, including
  `python-dotenv` and the MySQL driver.
- Document environment variables, database setup, migrations, and initial
  reference data.
- Verify database backup and restore procedures.

### 2. Test coverage for core workflows

- Add tests for creating and editing companies, contacts, and phone numbers.
- Verify relationships between companies, contacts, calls, and call plans.
- Test access for authenticated and unauthenticated users.
- Cover search, filters, sorting, and form boundary conditions.

### 3. Data quality and workflows

- Make validation consistent for registration numbers, phone numbers, email
  addresses, and websites.
- Verify company relationships with regions and districts.
- Clarify how duplicate contacts and phone numbers are handled.
- Make call statuses and scheduling behavior consistent across forms.

### 4. Performance and maintenance

- Measure database queries on key pages and remove unnecessary queries.
- Remove temporary diagnostic output from normal workflows or replace it with
  structured logging.
- Add automated formatting checks, Django system checks, and CI tests.
- Verify migrations and static-file collection with production settings.

## Definition of done

- Migrations match the models and apply successfully.
- Core workflows have tests, and existing tests pass.
- Configuration and secrets do not rely on values committed to source control.
- Setup instructions match the actual dependencies and configuration.

See [README.md](README.md) for setup instructions.

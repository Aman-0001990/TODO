# Flask TODO App

Simple TODO web application built with Flask and SQLAlchemy.

This repository contains a minimal CRUD TODO app that stores items in a local SQLite database. It's designed as a small demo or starter project for learning Flask and SQLAlchemy.

## Features

- Create, read, update and delete TODO items
- Server-rendered HTML templates (Jinja2)
- SQLite database via SQLAlchemy
- Ready for deployment with Gunicorn (Procfile included)

## Requirements

- Python 3.8+ (recommended 3.10+)
- pip

Dependencies are listed in `requirements.txt` (Flask, Flask-SQLAlchemy, Gunicorn, etc.).

## Quickstart (development)

1. Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Initialize the database (creates `todo.db`):

```bash
python -c "from app import db; db.create_all(); print('DB created')"
```

4. Run the app (development server):

```bash
python app.py
```

Open http://127.0.0.1:9000 in your browser (the app runs on port 9000 by default).

## Running with Gunicorn (production-like)

```bash
gunicorn app:app
```

A `Procfile` is included for platforms like Heroku:

```
web:gunicorn app:app
```

## Project structure

- `app.py` - main Flask application. Defines the `TODO` SQLAlchemy model and the routes for listing, creating, updating and deleting todos. Runs on port 9000 when executed directly.
- `requirements.txt` - pinned Python package dependencies.
- `Procfile` - uses Gunicorn to serve the app (useful for Heroku deploys).
- `templates/` - Jinja2 templates:
  - `base.html` - base layout
  - `index.html` - main page showing list and form to add todos
  - `update.html` - form for editing a todo
- `static/` - static assets (CSS, JS) and `intro.txt` included as an asset.
- `todo.db` (created at runtime) - SQLite database file.

## Usage

- Add a todo using the form on the homepage.
- Edit by clicking the update link (handled by `/update/<sno>`).
- Delete by clicking the delete link (handled by `/delete/<sno>`).

## Notes & Recommendations

- `app.run(debug=True)` is enabled in `app.py` for local development. Disable debugging and set appropriate configuration for production.
- The database is SQLite (`sqlite:///./todo.db`) and stored in the project root. For production consider PostgreSQL or another robust DB and set the `SQLALCHEMY_DATABASE_URI` from environment variables.
- Consider adding a small script or Flask CLI commands to automate DB initialization and migrations (e.g., using Flask-Migrate).

## Troubleshooting

- If the app fails to start because of missing packages, ensure you have activated the virtualenv and installed `requirements.txt`.
- If `todo.db` isn't created, run the DB init command above and check file permissions.

## Contributing

Small fixes and improvements are welcome. If you add features, please include tests and update the README accordingly.

## License

This project is provided as-is (no license specified). Add a license file if you plan to share it publicly.

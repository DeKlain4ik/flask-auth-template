# Flask Auth Template

A ready-to-use authentication boilerplate for Flask projects: registration, login, and logout powered by Flask-Login and Flask-SQLAlchemy. Drop it into a new project and skip rewriting auth from scratch every time.

## Stack

- Flask
- Flask-SQLAlchemy
- Flask-Login
- Flask-Migrate
- python-dotenv

## Setup

```bash
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env
# generate a secret key:
python -c "import secrets; print(secrets.token_hex(32))"
# paste it into .env as SECRET_KEY

python manage.py
```

The database is created automatically on first run.

## Structure

app/
├── init.py
├── settings.py # Flask app + login_manager
├── database.py # SQLAlchemy + migrations
├── urls.py # routes
auth/
├── init.py
├── models.py # User model
├── views.py # registration_view, login_view
templates/
├── registration.html
├── login.html
├── main.html
manage.py
requirements.txt
.env.example

## Protected routes

The homepage (`/`) requires authentication — unauthenticated users get redirected to `/login`.

## Using this template for a new project

1. Click **"Use this template"** on GitHub
2. `cp .env.example .env` and fill in a fresh `SECRET_KEY`
3. Update this README for your specific project

## License

MIT
# 🔐 Flask Auth Template

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/flask-3.x-green.svg)
![License](https://img.shields.io/badge/license-MIT-brightgreen.svg)

A ready-to-use authentication boilerplate for Flask projects: registration, login, and logout powered by **Flask-Login** and **Flask-SQLAlchemy**. Drop it into a new project and skip rewriting auth from scratch every time.

---

## 🛠 Tech Stack

* **Core Framework:** Flask
* **ORM & Database:** Flask-SQLAlchemy, Flask-Migrate
* **Authentication:** Flask-Login
* **Environment:** python-dotenv

---

## 🚀 Quick Start

### 1. Clone & Set Up Environment

    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt

### 2. Configure Environment Variables

    cp .env.example .env

Generate a secure secret key:

    python -c "import secrets; print(secrets.token_hex(32))"

> **Note:** Copy the generated string and paste it into `.env` as `SECRET_KEY`.

### 3. Run the Application

    python manage.py

*The database is initialized automatically on the first launch.*

---

## 📁 Project Structure

    .
    ├── app/
    │   ├── static/
    │   │   └── css/
    │   │       └── base.css
    │   ├── templates/
    │   │   └── base.html
    │   ├── __init__.py
    │   ├── database.py
    │   ├── settings.py
    │   └── urls.py
    ├── auth/
    │   ├── static/
    │   │   └── css/
    │   │       ├── login.css
    │   │       └── registration.css
    │   ├── templates/
    │   │   ├── login.html
    │   │   └── registration.html
    │   ├── __init__.py
    │   ├── app.py
    │   ├── models.py
    │   └── views.py
    ├── main_page/
    │   ├── static/
    │   │   └── css/
    │   │       └── main.css
    │   ├── templates/
    │   │   └── main.html
    │   ├── __init__.py
    │   ├── app.py
    │   └── views.py
    ├── .env.example
    ├── .gitignore
    ├── LICENSE
    ├── README.md
    ├── manage.py
    └── requirements.txt

---

## 🔒 Protected Routes

By default, the homepage (`/`) requires active authentication. Unauthenticated visitors are automatically redirected to `/login`.

---

## 💡 How to Use This Template

1. Click the **"Use this template"** button at the top of this GitHub repository.
2. Clone your new repository and run `cp .env.example .env`.
3. Set a fresh `SECRET_KEY` in `.env`.
4. Customize this `README.md` to match your new project!

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).
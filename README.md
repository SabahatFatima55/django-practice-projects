# Django Course – Practice Projects

This repository contains mini-projects I built while learning **Django**, following [CodeWithHarry's Django Course playlist](https://www.youtube.com/@CodeWithHarry) on YouTube.

## What is Django?

[Django](https://www.djangoproject.com/) is a high-level Python web framework that lets you build web applications quickly using clean, reusable code. It follows the **MVT (Model-View-Template)** pattern:

- **Model** – defines the data structure (database tables via Python classes)
- **View** – handles the logic: takes a request, processes it, and returns a response
- **Template** – the HTML file that defines how the response looks to the user

Django also comes with a built-in **admin panel**, a URL routing system (`urls.py`), and an ORM (Object-Relational Mapper) so you can talk to a database without writing raw SQL.

This repo tracks my progress through the course, from basic project setup to a small functional app.

---

## Projects in this repo

### 1. [TextUtils](./textutils)
A text-processing web app — the main project of the course. The user types/pastes text, selects one or more options, and gets the processed result.

**Features:**
- Remove Punctuations
- Convert to UPPERCASE
- Remove New Lines
- Remove Extra Spaces
- Character Count
- All options can be combined and applied together in a single request

**Concepts practiced:** Django views (`views.py`), URL routing (`urls.py`), templates with `{% url %}` tags, GET/POST form handling, CSRF protection, passing context data to templates.

**Run it:**
```bash
cd textutils
python manage.py runserver
```
Then open `http://127.0.0.1:8000/` in your browser.

---

### 2. [Personal Navigator](./Personal_Navigator)
A simple single-page app that returns a list of quick-access links (YouTube, Google, GitHub, LinkedIn, Stack Overflow) directly from a Django view using `HttpResponse`.

**Concepts practiced:** the most basic Django view — returning raw HTML directly from `views.py` without a template file, and connecting a view to a URL pattern.

**Run it:**
```bash
cd Personal_Navigator
python manage.py runserver
```

---

### 3. [mysite](./mysite)
The very first project scaffold created while learning Django project setup — `django-admin startproject`, understanding `settings.py`, and the default admin route.

**Concepts practiced:** project structure, `manage.py` commands, the Django admin panel basics.

**Run it:**
```bash
cd mysite
python manage.py runserver
```

---

## Tech Stack

- Python
- Django
- HTML, Bootstrap (for TextUtils UI)
- SQLite (default Django database)

## Course Reference

📺 Playlist followed: [CodeWithHarry – Django Course](https://www.youtube.com/@CodeWithHarry)

---



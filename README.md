# Eduprompt

Eduprompt is a Django web application with tools for studying, writing and working with documents.

Website: https://eduprompt.com.ng

## Features

The project includes pages and apps for:

- AI-assisted question solving
- Quiz generation
- Essay and project writing
- Grammar checking
- Notes and study planning
- User accounts
- Blog and SEO pages

Some features depend on external services and their environment configuration.

## Stack

- Python and Django 5.2
- Django templates
- HTML, CSS and JavaScript
- PostgreSQL configuration through `dj-database-url`
- Cloudinary
- Redis/Upstash integrations
- Django Allauth
- NLP and document-processing packages, including NLTK, spaCy and TextBlob

## Project layout

```text
new_project/       Django settings and URL configuration
users/             User and account functionality
ai_solver/         Question-solving features
quiz_generator/    Quiz generation
essay/             Essay workflows
project_writer/    Project-writing workflows
grammar_checker/   Grammar tools
note/              Notes
blog/              Blog pages
seo_pages/         SEO landing pages
templates/         Django templates
static/            CSS, JavaScript and other static files
```

## Run locally

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

On macOS or Linux:

```bash
source .venv/bin/activate
```

Install the requirements:

```bash
pip install -r requirements.txt
```

Set the environment variables needed for the database, email, media storage, Redis and any external services you plan to use.

Then run:

```bash
python manage.py check
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/.

## Before deployment

Review `new_project/settings.py` and make sure production uses `DEBUG=False`, a strong secret key, restricted `ALLOWED_HOSTS` and secure cookie settings. Do not use development settings on a public deployment.

## Automated testing

The repository includes automated tests for selected account flows, quiz subscription and usage rules, and project-writing input validation. GitHub Actions runs the configured checks and test suite on pushes and pull requests. This is a focused baseline, not comprehensive coverage; permissions, uploads, external-service failure handling and other critical paths still need broader tests.

## Contact

- Website: https://eduprompt.com.ng
- LinkedIn: https://www.linkedin.com/in/prosper-ezeh-21a002228/

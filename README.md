# Eduprompt

Eduprompt is a Django-based educational and productivity web application. Its codebase brings together study-support, writing and learning tools behind a server-rendered web interface.

**Website:** https://eduprompt.com.ng

## Application areas

The repository contains Django apps and templates for:

- AI-assisted question solving.
- Quiz generation.
- Essay and project-writing workflows.
- Grammar checking and writing assistance.
- Notes and study-planning pages.
- User registration and account flows.
- Blog and SEO landing-page content.
- Additional student-facing dashboards and learning utilities.

The exact availability of individual features depends on the current deployment configuration and third-party service credentials.

## Technology

- Python
- Django 5.2
- Django templates
- HTML, CSS and JavaScript
- PostgreSQL configuration through `dj-database-url`
- Cloudinary integration for media
- Redis/Upstash integrations
- Django Allauth for account features
- NLP and document-processing libraries, including NLTK, spaCy, TextBlob and PDF/document utilities

## Project structure

```text
.
├── new_project/       # Django project configuration and URL routing
├── users/             # User/account functionality
├── ai_solver/         # AI-assisted question-solving app
├── quiz_generator/    # Quiz generation
├── essay/             # Essay-related workflows
├── project_writer/    # Project-writing workflows
├── grammar_checker/   # Grammar and writing tools
├── note/              # Notes functionality
├── blog/              # Blog content
├── seo_pages/         # SEO landing pages
├── templates/         # Server-rendered HTML templates
└── static/            # CSS, JavaScript and static assets
```

## Local development

Create and activate a Python virtual environment:

```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
# macOS / Linux
# source .venv/bin/activate

pip install -r requirements.txt
```

Configure the environment variables required by the database, email, media storage, Redis and any external AI/document services. Never commit real API keys or production credentials.

Run Django checks and migrations before starting the development server:

```bash
python manage.py check
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/.

## Security and maintenance

Before deploying, review `new_project/settings.py` carefully. Production settings must use a strong secret key, disable debug mode, restrict allowed hosts, and enable secure cookie and HTTPS settings. Do not use development defaults in a public deployment.

The currently visible app-level test modules are Django placeholders. Add automated tests for authentication, permissions, AI-provider failures, file uploads, quiz generation and writing workflows.

## Contact

- Website: https://eduprompt.com.ng
- LinkedIn: https://www.linkedin.com/in/prosper-ezeh-21a002228/

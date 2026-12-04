# Contributing

## Local development

1. Use a supported Python version compatible with the pinned dependencies.
2. Create and activate a virtual environment.
3. Install dependencies with `pip install -r requirements.txt`.
4. Configure required environment variables for database, email, media and external services.
5. Run `python manage.py check`, migrations and relevant tests.

## Engineering expectations

- Keep Django views focused and move reusable domain logic into services/forms where useful.
- Use Django forms or serializers to validate user input.
- Enforce authentication and object-level permissions on private student content.
- Escape or sanitize untrusted content; never mark AI-generated HTML safe without sanitization.
- Handle external AI/document service errors and timeouts gracefully.
- Keep credentials in deployment environment variables.
- Add tests for permissions, uploads, form validation, provider failures and generated content.

## Pull request checklist

- [ ] The change solves a defined user or maintenance problem.
- [ ] Authentication and permissions are correct.
- [ ] Forms and uploaded files are validated.
- [ ] Mobile and keyboard accessibility have been checked.
- [ ] Relevant tests and Django system checks pass.
- [ ] No credentials or private user data are committed.

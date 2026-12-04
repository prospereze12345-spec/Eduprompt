# Security Policy

## Reporting

Do not publish exploitable details, credentials or personal information in a public issue. Use GitHub private vulnerability reporting, if enabled, or contact the repository maintainer privately through GitHub.

Include the affected page or endpoint, reproduction steps, impact and a safe proof of concept. Do not attach real student records, tokens or passwords.

## Security baseline

- Production must use a strong secret key and `DEBUG=False`.
- Restrict `ALLOWED_HOSTS` to actual deployment hosts; never use a wildcard.
- Keep database, email, payment, AI, OAuth and media credentials out of source control.
- Enforce authentication and object-level permissions for student documents and generated content.
- Validate file uploads and apply size/type limits.
- Sanitize any rich text or HTML originating from users or AI providers before rendering it as HTML.
- Enable secure cookies and HTTPS-related settings in production.
- Review Django deployment checks and dependency alerts before each release.

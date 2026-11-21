# 17 — Security Considerations

## API Key Management

- Stored in `.env` (gitignored).
- Loaded via `python-dotenv`.
- Never committed to source control.

## Upload Safety

- Validate file type (`.pdf`).
- Validate file size (limit, e.g., 10MB).
- Avoid executing uploaded content.

## Sensitive Data

- Avoid logging document contents.
- Consider data retention policies.

## Current Status

Basic security. File size validation planned with UI.
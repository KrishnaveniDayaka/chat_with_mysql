
# Chat with MySQL

Ask questions in plain English and get answers from your MySQL database.
Built with FastAPI, MySQL, Google Gemini API, and HTML/JS.

## Security
- AI-generated SQL is validated (single read-only SELECT only).
- The app connects with a MySQL user that has SELECT-only permission.
- Secrets are kept in `.env` (git-ignored).

## Status
Work in progress. Project setup complete.
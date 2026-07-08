# Contributing

Thanks for your interest in improving ClassOps.

## Development Workflow

1. Fork the repository and create a feature branch.
2. Set up the backend by following the README quick start.
3. Keep secrets in `backend/.env`; never commit real credentials.
4. Make focused changes with clear commit messages.
5. Run the validation checks before opening a pull request.

## Local Checks

From the repository root:

```bash
python -m compileall backend/app backend/app.py backend/wsgi.py
cd backend && pytest -q
```

If you change dependencies, update `backend/requirements.txt` and explain why in the pull request.

## Pull Request Guidelines

- Describe the problem and the solution.
- Include screenshots or API examples when behavior changes.
- Mention database schema changes explicitly.
- Keep unrelated refactors out of feature pull requests.
- Confirm that no `.env`, upload, log, or virtual environment files are included.

## Code Style

- Prefer small Flask blueprints with explicit route responsibilities.
- Read configuration from `app.config` or environment variables.
- Return consistent JSON responses and meaningful HTTP status codes.
- Keep comments short and useful.

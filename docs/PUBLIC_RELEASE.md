# Public Release Guide

This repository was created from the clean public-ready release branch of the original private development repository.

## Release State

- This public repository starts from a single clean release commit.
- Historical private development commits are intentionally excluded.
- Runtime secrets and environment-specific settings are not committed.

## Maintainer Checklist

- Rotate any credentials that appeared in the old private development history.
- Keep `.env`, uploads, logs, virtual environments, and editor swap files out of Git.
- Use `backend/.env.example` as the configuration template.
- Keep CI passing before merging pull requests.
- Review `SECURITY.md` before accepting vulnerability reports.

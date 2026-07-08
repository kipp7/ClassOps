# Changelog

All notable changes to this project will be documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project uses semantic versioning where practical.

## [Unreleased]

### Added

- Public-ready README with setup, API overview, and configuration reference.
- Security policy, contribution guide, code of conduct, and MIT license.
- Environment variable based backend configuration.
- Example backend environment file.
- API, architecture, and deployment documentation.
- Pytest-based backend smoke tests and CI test execution.
- Docker, Docker Compose, Makefile commands, and health check endpoint.

### Changed

- Removed hardcoded database, mail, and token secrets from Flask configuration.
- Passwords are now stored with Werkzeug password hashes, with legacy plaintext values upgraded after successful login.

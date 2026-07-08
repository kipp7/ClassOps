# Public Release Guide

This repository is professionally prepared for public review, but the original
`main` history previously contained development credentials. Do not switch the
existing repository to public visibility until one of the safe release paths
below is completed.

## Current State

- `main` contains the full project history and the professionalization commit.
- `codex/public-ready-clean` is an orphan branch with a single clean public-ready
  commit and no historical credential matches from the release audit.
- The repository is still private.

## Recommended Release Paths

### Option A: New Public Repository

Use this when you want the safest public launch with no risk of exposing private
history.

1. Create a new GitHub repository, for example `ClassApp`.
2. Push `codex/public-ready-clean` to that repository as `main`.
3. Keep the original private repository as the development archive.
4. Rotate any credentials that appeared in the old private history.
5. Make the new repository public.

### Option B: Rewrite This Repository

Use this only if you want the existing GitHub repository URL to become public.

1. Rotate all previously committed credentials.
2. Replace `main` with the clean branch:

   ```bash
   git checkout codex/public-ready-clean
   git branch -M main
   git push origin main --force-with-lease
   ```

3. Confirm that only the clean root commit remains in public history.
4. Make the repository public from GitHub settings.

## Final Safety Checklist

- Real database passwords have been rotated.
- Mail app passwords have been revoked and recreated.
- The Flask `SECRET_KEY` has been replaced in production.
- No `.env`, uploads, logs, virtual environments, or editor swap files are tracked.
- CI passes on the public release branch.
- Repository description, topics, license, README, and docs are visible and accurate.

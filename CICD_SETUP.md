# CI/CD setup (EECE430 – Assignment 6)

Pipeline file: `.github/workflows/ci.yml`

| Job | Runs on | What it does |
|-----|---------|--------------|
| `test` | GitHub's `ubuntu-24.04` VM | installs deps, `manage.py check`, `manage.py test`, builds the Docker image, pushes it to `ghcr.io/<owner>/<repo>:latest` |
| `deploy` | your self-hosted runner (label `portfolio-deploy`) | logs in to GHCR, pulls the image, replaces the `inventory-agent` container, serves on http://localhost:8000 |

## One-time setup

1. **Rotate the Groq key** – the old `.env` was committed to the previous repo's history.
   Create a new key at console.groq.com and revoke the old one.
2. **Create the repo and push** (see commands in the chat reply), then in GitHub:
   `Settings → Secrets and variables → Actions → New repository secret`
   name `GROQ_API_KEY`, value = your *new* key.
3. **Collaborator:** `Settings → Collaborators → Add people` → invite the instructor
   (am38@aub.edu.lb – if GitHub can't find the email, ask for their GitHub username).
4. **Self-hosted runner** (on the lab machine, Docker Desktop running in Linux-container mode):
   `Settings → Actions → Runners → New self-hosted runner`, follow the download/config commands,
   runner name `portfolio-local`, extra label `portfolio-deploy`, answer **N** to "run as service".
   Then start it with `.\run.cmd` (Windows) or `./run.sh` (macOS/Linux) and leave it running.

## Demo

1. Runner running + Docker Desktop running.
2. Change something visible (e.g. `chat/templates/chat.html`), `git add . && git commit -m "demo" && git push`.
3. Watch **Actions** tab: `test` then `deploy` go green.
4. Refresh http://localhost:8000 – the change is live.

## Notes

- `.env` is git-ignored and docker-ignored: the key is never in the repo or the (public) image.
  In deployment it is injected at `docker run` time from the `GROQ_API_KEY` secret.
- CI uses a dummy key for `manage.py check`/`test` because `chat/agent.py` creates the API client at import time.
- The SQLite database (`db.sqlite3`) lives inside the container, so it resets to the image's copy on each deploy.

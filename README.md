# Stage Lab: Docker image promotion across stages

A small FastAPI service showing how one Docker image can move from development to staging to production without being rebuilt.

## Flow

```text
push to dev      ──► build image  stage-lab:dev      ──► start app-dev
push to staging  ──► retag dev     as stage-lab:staging ──► start app-staging
push to main     ──► retag staging as stage-lab:prod    ──► start app-prod
```

The workflow runs on a self-hosted GitHub Actions runner and keeps images on that machine.

## Structure

```text
stage-lab/
├── app.py
├── Dockerfile
├── .env.dev
├── .env.staging
├── .env.prod
└── .github/workflows/deploy.yml
```

## Run locally

```bash
docker build -t stage-lab:dev .
docker run -p 8000:8000 --env-file .env.dev stage-lab:dev
```

Open http://localhost:8000 to see the stage and version.

## Note

The workflow expects `$HOME/stage-lab/docker-compose.yml` on the runner, with services `app-dev`, `app-staging` and `app-prod`. That file is not part of this repository.

## Tools

Python, FastAPI, Docker, Docker Compose, GitHub Actions

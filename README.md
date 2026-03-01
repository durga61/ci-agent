# GitHub Actions Pipeline Monitor (Python)

This project monitors GitHub Actions workflow runs, fetches logs, builds a structured payload, sends it to an AI model for RCA and fix suggestions, opens PRs when appropriate, and persists outcomes in Postgres. A FastAPI dashboard aggregates intelligence across repos.

## Key features
- Poll GitHub Actions runs (including non-PR runs)
- Deduplicate by workflow_run_id
- Store logs and outcomes in Postgres
- Model-agnostic AI provider interface (LangChain inside provider)
- FastAPI dashboard for insights

## Configure
Set environment variables (example):
- `GITHUB_TOKEN`
- `GITHUB_REPOS=org/repo1,org/repo2`
- `POLL_INTERVAL_SECONDS=60`
- `DATABASE_URL=postgresql://user:pass@localhost:5432/pipeline_intel`
- `AI_PROVIDER=openai`
- `AI_MODEL=gpt-4.1` (or your preferred model)

## Run
- Start the dashboard: `uvicorn src.dashboard.api:app --reload`
- Start the poller: `python -m src.pipeline.scheduler`

## Run with Docker
1. Edit `.env` with your values (GitHub token, repos, OpenAI key).
2. Start all services: `docker-compose up --build`
3. Dashboard is available at `http://localhost:8000`.

## Notes
- AI provider is implemented via LangChain inside `src/ai/langchain_provider.py`.
- The pipeline is deterministic; you can swap in LangGraph for the AI decision step later.

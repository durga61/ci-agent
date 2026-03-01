import asyncio
from src.config.config import load_settings
from src.github.client import GitHubClient
from src.github.actions import list_workflow_runs
from src.github.logs import download_run_logs
from src.payload.builder import build_payload
from src.payload.dedupe import is_run_processed
from src.ai.langchain_provider import LangChainOpenAIProvider
from src.storage.db import create_pool
from src.storage.queries import insert_workflow_run, insert_run_logs

async def poll_once() -> None:
    settings = load_settings()
    pool = await create_pool(settings.database_url)
    gh = GitHubClient(settings.github_token)
    ai = LangChainOpenAIProvider(settings.ai_model)

    try:
        for repo in settings.github_repos:
            runs = await list_workflow_runs(gh, repo)
            for run in runs:
                run_id = run.get("id")
                if run_id is None:
                    continue

                if await is_run_processed(pool, run_id):
                    continue

                logs = await download_run_logs(gh, repo, run_id)
                payload = build_payload(run, repo, logs)
                ai_result = await ai.analyze(payload.model_dump(by_alias=True))

                pr_id = None
                if run.get("pull_requests"):
                    pr_id = run["pull_requests"][0].get("id")

                await insert_workflow_run(pool, {
                    "workflow_run_id": run_id,
                    "pr_id": pr_id,
                    "repo_full_name": repo,
                    "status": run.get("status"),
                    "conclusion": run.get("conclusion"),
                    "commit_sha": run.get("head_sha"),
                    "run_number": run.get("run_number"),
                    "run_url": run.get("html_url"),
                    "created_at": run.get("created_at"),
                    "actor": (run.get("actor") or {}).get("login"),
                    "triggering_actor": (run.get("triggering_actor") or {}).get("login"),
                })

                await insert_run_logs(pool, run_id, logs)

                # Placeholder: store ai_result and possibly create PR
                _ = ai_result

    finally:
        await gh.close()
        await pool.close()

if __name__ == "__main__":
    asyncio.run(poll_once())

import asyncio
import logging
from datetime import datetime
from src.config.config import load_settings
from src.github.client import GitHubClient
from src.github.actions import list_workflow_runs
from src.github.logs import download_run_logs
from src.payload.builder import build_payload
from src.payload.dedupe import is_run_processed
from src.ai.langchain_provider import LangChainOpenAIProvider
from src.storage.db import create_pool
from src.storage.queries import insert_workflow_run, insert_run_logs

logger = logging.getLogger(__name__)


def _parse_github_timestamp(value: str | None) -> datetime | None:
    if not value:
        return None
    # GitHub uses ISO8601 with trailing Z. Convert for Python parser.
    return datetime.fromisoformat(value.replace("Z", "+00:00"))

async def poll_once() -> None:
    settings = load_settings()
    pool = await create_pool(settings.database_url)
    gh = GitHubClient(settings.github_token)
    ai = LangChainOpenAIProvider(settings.ai_model)

    try:
        for repo in settings.github_repos:
            try:
                runs = await list_workflow_runs(gh, repo)
            except Exception as exc:
                logger.exception("Failed to list workflow runs for repo=%s: %s", repo, exc)
                continue

            for run in runs:
                try:
                    run_id = run.get("id")
                    if run_id is None:
                        continue

                    if await is_run_processed(pool, run_id):
                        continue

                    # Process only completed runs so we don't lock out in-progress runs early.
                    if run.get("status") != "completed":
                        continue

                    logs = await download_run_logs(gh, repo, run_id)
                    if logs is None:
                        logger.warning("Skipping run_id=%s repo=%s; logs unavailable", run_id, repo)
                        continue

                    payload = build_payload(run, repo, logs)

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
                        "created_at": _parse_github_timestamp(run.get("created_at")),
                        "actor": (run.get("actor") or {}).get("login"),
                        "triggering_actor": (run.get("triggering_actor") or {}).get("login"),
                    })

                    await insert_run_logs(pool, run_id, logs)

                    # Analyze only failing-style runs to avoid unnecessary model load/cost.
                    conclusion = (run.get("conclusion") or "").lower()
                    if conclusion not in {"failure", "timed_out", "cancelled", "action_required"}:
                        continue

                    # Run is already persisted, so AI failures won't cause duplicate reprocessing.
                    try:
                        ai_result = await ai.analyze(payload.model_dump(by_alias=True))
                        # Placeholder: store ai_result and possibly create PR
                        _ = ai_result
                    except Exception as exc:
                        logger.exception("AI analysis failed for repo=%s run_id=%s: %s", repo, run_id, exc)
                except Exception as exc:
                    logger.exception("Failed processing run for repo=%s run_id=%s: %s", repo, run.get("id"), exc)
                    continue

    finally:
        await gh.close()
        await pool.close()

if __name__ == "__main__":
    asyncio.run(poll_once())

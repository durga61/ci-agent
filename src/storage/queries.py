from typing import Dict, Any, Optional
import asyncpg

async def insert_workflow_run(pool: asyncpg.Pool, run: Dict[str, Any]) -> None:
    await pool.execute(
        """
        INSERT INTO workflow_runs (
            workflow_run_id, pr_id, repo_full_name, status, conclusion,
            commit_sha, run_number, run_url, created_at, actor, triggering_actor
        ) VALUES ($1,$2,$3,$4,$5,$6,$7,$8,$9,$10,$11)
        ON CONFLICT (workflow_run_id) DO NOTHING
        """,
        run.get("workflow_run_id"),
        run.get("pr_id"),
        run.get("repo_full_name"),
        run.get("status"),
        run.get("conclusion"),
        run.get("commit_sha"),
        run.get("run_number"),
        run.get("run_url"),
        run.get("created_at"),
        run.get("actor"),
        run.get("triggering_actor"),
    )

async def insert_run_logs(pool: asyncpg.Pool, workflow_run_id: int, log_text: str) -> None:
    await pool.execute(
        "INSERT INTO run_logs (workflow_run_id, log_text) VALUES ($1, $2) ON CONFLICT (workflow_run_id) DO NOTHING",
        workflow_run_id,
        log_text,
    )

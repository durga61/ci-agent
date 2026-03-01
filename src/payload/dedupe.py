from typing import Optional
import asyncpg

async def is_run_processed(pool: asyncpg.Pool, workflow_run_id: int) -> bool:
    row = await pool.fetchrow("SELECT workflow_run_id FROM workflow_runs WHERE workflow_run_id = $1", workflow_run_id)
    return row is not None

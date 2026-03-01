import io
import zipfile
from typing import Dict, Any
from .client import GitHubClient

async def download_run_logs(client: GitHubClient, repo_full_name: str, run_id: int) -> str:
    owner, repo = repo_full_name.split("/")
    resp = await client.get(f"/repos/{owner}/{repo}/actions/runs/{run_id}/logs")
    resp.raise_for_status()

    # GitHub returns a ZIP. Extract all text into one string.
    with zipfile.ZipFile(io.BytesIO(resp.content)) as zf:
        logs = []
        for name in zf.namelist():
            with zf.open(name) as f:
                logs.append(f.read().decode("utf-8", errors="replace"))
        return "\n".join(logs)

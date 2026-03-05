import io
import zipfile
from typing import Optional
import httpx
from .client import GitHubClient

async def download_run_logs(client: GitHubClient, repo_full_name: str, run_id: int) -> Optional[str]:
    owner, repo = repo_full_name.split("/")
    try:
        resp = await client.get(f"/repos/{owner}/{repo}/actions/runs/{run_id}/logs")
        resp.raise_for_status()
    except httpx.HTTPStatusError:
        # Common during transient states: logs not ready yet, permission issues, etc.
        return None

    # GitHub returns a ZIP. Extract all text into one string.
    try:
        with zipfile.ZipFile(io.BytesIO(resp.content)) as zf:
            logs = []
            for name in zf.namelist():
                with zf.open(name) as f:
                    logs.append(f.read().decode("utf-8", errors="replace"))
            return "\n".join(logs)
    except zipfile.BadZipFile:
        return None

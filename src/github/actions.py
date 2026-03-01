from typing import Dict, List, Any
from .client import GitHubClient

async def list_workflow_runs(client: GitHubClient, repo_full_name: str, per_page: int = 20) -> List[Dict[str, Any]]:
    owner, repo = repo_full_name.split("/")
    resp = await client.get(f"/repos/{owner}/{repo}/actions/runs", params={"per_page": per_page})
    resp.raise_for_status()
    data = resp.json()
    return data.get("workflow_runs", [])

async def get_workflow_run(client: GitHubClient, repo_full_name: str, run_id: int) -> Dict[str, Any]:
    owner, repo = repo_full_name.split("/")
    resp = await client.get(f"/repos/{owner}/{repo}/actions/runs/{run_id}")
    resp.raise_for_status()
    return resp.json()

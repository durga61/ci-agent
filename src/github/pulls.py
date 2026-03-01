from typing import Dict, Any
from .client import GitHubClient

async def create_pull_request(
    client: GitHubClient,
    repo_full_name: str,
    title: str,
    body: str,
    head: str,
    base: str,
) -> Dict[str, Any]:
    owner, repo = repo_full_name.split("/")
    resp = await client.post(
        f"/repos/{owner}/{repo}/pulls",
        json={"title": title, "body": body, "head": head, "base": base},
    )
    resp.raise_for_status()
    return resp.json()

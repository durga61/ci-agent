import httpx
from typing import Any, Dict, Optional

class GitHubClient:
    def __init__(self, token: str, base_url: str = "https://api.github.com"):
        self._token = token
        self._base_url = base_url
        self._client = httpx.AsyncClient(
            base_url=base_url,
            headers={"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json"},
            timeout=30.0,
            follow_redirects=True,
        )

    async def get(self, path: str, params: Optional[Dict[str, Any]] = None) -> httpx.Response:
        return await self._client.get(path, params=params)

    async def post(self, path: str, json: Dict[str, Any]) -> httpx.Response:
        return await self._client.post(path, json=json)

    async def close(self) -> None:
        await self._client.aclose()

from dataclasses import dataclass
import os
from typing import List

@dataclass(frozen=True)
class Settings:
    github_token: str
    github_repos: List[str]
    poll_interval_seconds: int
    database_url: str
    ai_provider: str
    ai_model: str


def load_settings() -> Settings:
    repos = [r.strip() for r in os.getenv("GITHUB_REPOS", "").split(",") if r.strip()]
    return Settings(
        github_token=os.getenv("GITHUB_TOKEN", ""),
        github_repos=repos,
        poll_interval_seconds=int(os.getenv("POLL_INTERVAL_SECONDS", "60")),
        database_url=os.getenv("DATABASE_URL", ""),
        ai_provider=os.getenv("AI_PROVIDER", "openai"),
        ai_model=os.getenv("AI_MODEL", "gpt-4.1"),
    )

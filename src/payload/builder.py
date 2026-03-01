from datetime import datetime, timezone
from typing import Dict, Any
from .schema import Payload


def build_payload(run: Dict[str, Any], repo_full_name: str, logs: str) -> Payload:
    pr = (run.get("pull_requests") or [{}])[0]
    payload = Payload(
        timestamp=datetime.now(timezone.utc).isoformat(),
        workflow_run={
            "id": run.get("id"),
            "name": run.get("name"),
            "commit-sha": run.get("head_sha"),
            "conclusion": run.get("conclusion"),
            "run_number": run.get("run_number"),
            "status": run.get("status"),
            "url": run.get("html_url"),
            "created_at": run.get("created_at"),
            "actor": (run.get("actor") or {}).get("login"),
            "triggering_actor": (run.get("triggering_actor") or {}).get("login"),
        },
        repository={"full_name": repo_full_name},
        pull_request={
            "number": pr.get("number"),
            "title": pr.get("title"),
            "author": (pr.get("user") or {}).get("login"),
            "base_branch": (pr.get("base") or {}).get("ref"),
            "head_branch": (pr.get("head") or {}).get("ref"),
        },
        pipeline_logs=logs,
    )
    return payload

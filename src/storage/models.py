from pydantic import BaseModel
from typing import Optional

class WorkflowRunRecord(BaseModel):
    workflow_run_id: int
    pr_id: Optional[int]
    repo_full_name: str
    status: Optional[str]
    conclusion: Optional[str]
    commit_sha: Optional[str]
    run_number: Optional[int]
    run_url: Optional[str]
    created_at: Optional[str]
    actor: Optional[str]
    triggering_actor: Optional[str]

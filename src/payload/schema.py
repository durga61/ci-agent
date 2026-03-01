from pydantic import BaseModel, Field
from typing import Optional

class WorkflowRun(BaseModel):
    id: int
    name: str
    commit_sha: str = Field(alias="commit-sha")
    conclusion: Optional[str]
    run_number: int
    status: str
    url: str
    created_at: str
    actor: Optional[str]
    triggering_actor: Optional[str]

class RepositoryInfo(BaseModel):
    full_name: str

class PullRequestInfo(BaseModel):
    number: Optional[int]
    title: Optional[str]
    author: Optional[str]
    base_branch: Optional[str]
    head_branch: Optional[str]

class Payload(BaseModel):
    timestamp: str
    workflow_run: WorkflowRun
    repository: RepositoryInfo
    pull_request: PullRequestInfo
    pipeline_logs: str

from pydantic import BaseModel

class PatternSummary(BaseModel):
    pattern_id: int
    summary: str
    count: int

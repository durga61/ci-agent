from fastapi import APIRouter
from src.dashboard.schemas import PatternSummary

router = APIRouter(prefix="/patterns", tags=["patterns"])

@router.get("", response_model=list[PatternSummary])
async def list_patterns():
    return []

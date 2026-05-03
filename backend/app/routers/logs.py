from fastapi import APIRouter, Query

from app.schemas.threat import DefenseEvent, LogVerificationResult
from app.services.secure_logger import list_events, verify_log_chain


router = APIRouter(tags=["logs"])


@router.get("/events", response_model=list[DefenseEvent])
def get_events(limit: int = Query(default=50, ge=1, le=200)) -> list[DefenseEvent]:
    return list_events(limit=limit)


@router.get("/logs/verify", response_model=LogVerificationResult)
def verify_logs() -> LogVerificationResult:
    return verify_log_chain()

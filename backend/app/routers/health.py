from fastapi import APIRouter

from app.core.config import ensure_directories


router = APIRouter(tags=["health"])


@router.get("/health")
def health_check() -> dict[str, str]:
    ensure_directories()
    return {"status": "ok", "service": "autonomous-cyber-defense"}

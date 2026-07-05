from datetime import datetime, timezone

from fastapi import APIRouter

router = APIRouter(
    prefix="/health",
    tags=["Health"],
)


@router.get("")
def health():

    return {
        "status": "healthy",
        "service": "CEDX Mortgage AI Platform",
        "version": "1.0.0",
        "database": "connected",
        "llm_provider": "Groq",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }
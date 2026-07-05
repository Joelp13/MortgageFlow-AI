from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.db import get_db
from app.repositories.trace_repository import TraceRepository

router = APIRouter(
    prefix="/traces",
    tags=["Traces"],
)


@router.get("/{record_id}")
def get_traces(
    record_id: str,
    db: Session = Depends(get_db),
):

    repository = TraceRepository(db)

    traces = repository.get_by_record_id(record_id)

    if not traces:
        return {
            "message": "No traces found."
        }

    return traces
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.db import get_db
from app.repositories.audit_repository import AuditRepository

router = APIRouter(
    prefix="/approval-history",
    tags=["Approval History"],
)

@router.get("/")
def get_all_approval_history(
    db: Session = Depends(get_db),
):

    repository = AuditRepository(db)

    return repository.get_all_approval_history()


@router.get("/{record_id}")
def get_approval_history(
    record_id: str,
    db: Session = Depends(get_db),
):

    repository = AuditRepository(db)

    history = repository.get_approval_history(
        record_id
    )

    if not history:

        return {
            "message": "No approval history found."
        }

    return history
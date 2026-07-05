from fastapi import APIRouter, Depends
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session

from app.database.db import get_db

from app.repositories.audit_repository import AuditRepository
from app.repositories.application_repository import ApplicationRepository
from app.repositories.trace_repository import TraceRepository
from app.repositories.exception_repository import ExceptionRepository

from app.services.audit_export_service import AuditExportService

router = APIRouter(
    prefix="/audit",
    tags=["Audit"],
)


@router.get("/{record_id}")
def get_audit_history(
    record_id: str,
    db: Session = Depends(get_db),
):
    """
    Returns the complete audit history
    for a mortgage application.
    """

    repository = AuditRepository(db)

    events = repository.get_events(record_id)

    if not events:
        return {
            "message": "No audit events found."
        }

    return events


@router.get("/export/{record_id}")
def export_audit_package(
    record_id: str,
    db: Session = Depends(get_db),
):
    """
    Generates a downloadable ZIP containing
    the governance artifacts for a mortgage
    application.
    """

    service = AuditExportService(
        application_repository=ApplicationRepository(db),
        audit_repository=AuditRepository(db),
        trace_repository=TraceRepository(db),
        exception_repository=ExceptionRepository(db),
    )

    zip_path = service.export(record_id)

    return FileResponse(
        path=zip_path,
        media_type="application/zip",
        filename=f"audit_package_{record_id}.zip",
    )
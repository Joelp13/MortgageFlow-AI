from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.db import get_db
from app.repositories.exception_repository import ExceptionRepository

router = APIRouter(
    prefix="/exceptions",
    tags=["Exceptions"],
)


@router.get("/")
def get_all_exceptions(
    db: Session = Depends(get_db),
):

    repository = ExceptionRepository(db)

    return repository.get_all()


@router.get("/unresolved")
def get_unresolved_exceptions(
    db: Session = Depends(get_db),
):

    repository = ExceptionRepository(db)

    return repository.unresolved()


@router.get("/{record_id}")
def get_exception(
    record_id: str,
    db: Session = Depends(get_db),
):

    repository = ExceptionRepository(db)

    exceptions = repository.get_by_record_id(record_id)

    if not exceptions:
        return {
            "message": "No exception records found."
        }

    return exceptions
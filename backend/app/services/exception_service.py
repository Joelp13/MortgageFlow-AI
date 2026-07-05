from app.models.contracts import ExceptionRecord
from app.models.entities import ExceptionQueue
from app.repositories.exception_repository import ExceptionRepository


class ExceptionService:
    """
    Persists workflow exceptions to the exception queue.
    """

    def __init__(self, db):
        self.repository = ExceptionRepository(db)

    def record(
        self,
        exception: ExceptionRecord,
    ) -> None:

        entity = ExceptionQueue(
            record_id=exception.record_id,
            reason_code=exception.reason_code,
            reason_class=exception.severity.value,
            details=exception.message,
            resolved=False,
        )

        self.repository.add(entity)
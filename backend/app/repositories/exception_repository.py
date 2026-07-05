from sqlalchemy.orm import Session

from app.models.entities import ExceptionQueue


class ExceptionRepository:

    def __init__(self, db: Session):
        self.db = db

    def add(self, exception: ExceptionQueue):
        self.db.add(exception)
        self.db.commit()
        self.db.refresh(exception)
        return exception

    def get_all(self):
        return self.db.query(ExceptionQueue).all()
    

    def get_by_record_id(
        self,
        record_id: str,
    ):

        return (
            self.db.query(ExceptionQueue)
            .filter(ExceptionQueue.record_id == record_id)
            .order_by(ExceptionQueue.created_at.desc())
            .all()
        )

    def unresolved(self):
        return (
            self.db.query(ExceptionQueue)
            .filter(ExceptionQueue.resolved == False)
            .all()
        )

    def resolve(self, exception: ExceptionQueue):
        exception.resolved = True
        self.db.commit()
        self.db.refresh(exception)
        return exception
from sqlalchemy.orm import Session

from app.models.entities import AgentTrace


class TraceRepository:

    def __init__(self, db: Session):
        self.db = db

    def add(
        self,
        trace: AgentTrace,
    ):

        self.db.add(trace)

        self.db.commit()

        self.db.refresh(trace)

        return trace

    def get_by_record_id(
        self,
        record_id: str,
    ):

        return (
            self.db.query(AgentTrace)
            .filter(AgentTrace.record_id == record_id)
            .order_by(AgentTrace.timestamp.asc())
            .all()
        )
from sqlalchemy.orm import Session

from app.models.entities import (
    AgentTrace,
    ApprovalHistory,
    AuditEvent,
)


class AuditRepository:

    def __init__(self, db: Session):
        self.db = db

    def add_trace(self, trace: AgentTrace):
        self.db.add(trace)
        self.db.commit()

    def add_event(self, event: AuditEvent):
        self.db.add(event)
        self.db.commit()

    def add_approval(self, approval: ApprovalHistory):
        self.db.add(approval)
        self.db.commit()

    def get_traces(self, record_id: str):
        return (
            self.db.query(AgentTrace)
            .filter(AgentTrace.record_id == record_id)
            .all()
        )

    def get_events(
        self,
        record_id: str,
    ):
        return (
            self.db.query(AuditEvent)
            .filter(AuditEvent.record_id == record_id)
            .order_by(AuditEvent.sequence.asc())
            .all()
        )
    
    def get_approval_history(
        self,
        record_id: str,
    ):

        return (
            self.db.query(ApprovalHistory)
            .filter(
                ApprovalHistory.record_id == record_id
            )
            .order_by(
                ApprovalHistory.timestamp.desc()
            )
            .all()
        )
    
    def get_all_approval_history(self):

            return (
                self.db.query(ApprovalHistory)
                .order_by(
                    ApprovalHistory.timestamp.desc()
                )
                .all()
            )   
from datetime import datetime

from app.models.entities import AuditEvent, ApprovalHistory
from app.repositories.audit_repository import AuditRepository


class AuditService:

    def __init__(self, db):
        self.repository = AuditRepository(db)

    def record(
        self,
        record_id: str,
        actor: str,
        action: str,
        sequence: int,
    ):

        event = AuditEvent(
            sequence=sequence,
            actor=actor,
            action=action,
            record_id=record_id,
            timestamp=datetime.utcnow(),
        )

        self.repository.add_event(event)

    def record_approval(
        self,
        record_id: str,
        state: str,
        actor: str,
        reason: str,
    ):

        approval = ApprovalHistory(
            record_id=record_id,
            state=state,
            actor=actor,
            reason=reason,
            timestamp=datetime.utcnow(),
        )

        self.repository.add_approval(approval)
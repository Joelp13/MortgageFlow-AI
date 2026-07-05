from app.database.db import Base
from app.database.db import engine

from app.models.entities import (
    Application,
    ExceptionQueue,
    ApprovalHistory,
    AgentTrace,
    AuditEvent,
)


def initialize_database():

    Base.metadata.create_all(bind=engine)
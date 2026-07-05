from datetime import datetime

from sqlalchemy import Boolean
from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Float
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Text

from app.database.db import Base


class Application(Base):
    __tablename__ = "applications"

    id = Column(Integer, primary_key=True, index=True)

    record_id = Column(String(50), nullable=False)

    owner = Column(String(100), nullable=False)

    deadline = Column(String(50), nullable=False)

    category = Column(String(100), nullable=True)

    amount = Column(Float, nullable=True)

    notes = Column(Text, nullable=True)

    version = Column(Integer, default=1)

    source_type = Column(String(20), nullable=False)

    normalized = Column(Boolean, default=False)

    status = Column(String(50), default="pending")

    created_at = Column(DateTime, default=datetime.utcnow)


class ExceptionQueue(Base):
    __tablename__ = "exception_queue"

    id = Column(Integer, primary_key=True)

    record_id = Column(String(50), nullable=False)

    reason_code = Column(String(100), nullable=False)

    reason_class = Column(String(5), nullable=False)

    details = Column(Text)

    resolved = Column(Boolean, default=False)

    created_at = Column(DateTime, default=datetime.utcnow)


class ApprovalHistory(Base):
    __tablename__ = "approval_history"

    id = Column(Integer, primary_key=True)

    record_id = Column(String(50), nullable=False)

    state = Column(String(50))

    actor = Column(String(100))

    reason = Column(Text)

    timestamp = Column(DateTime, default=datetime.utcnow)


class AgentTrace(Base):
    __tablename__ = "agent_traces"

    id = Column(Integer, primary_key=True)

    record_id = Column(String(50), nullable=False)

    agent = Column(String(100))

    model = Column(String(100))

    latency_ms = Column(Float)

    tokens_in = Column(Integer)

    tokens_out = Column(Integer)

    cost_usd = Column(Float)

    retries = Column(Integer, default=0)

    status = Column(String(50))

    verdict = Column(String(50))

    timestamp = Column(DateTime, default=datetime.utcnow)

    prompt_version = Column(String(50), nullable=True)

    run_id = Column(String(100), nullable=False, index=True)


class AuditEvent(Base):
    __tablename__ = "audit_events"

    id = Column(Integer, primary_key=True)

    sequence = Column(Integer)

    actor = Column(String(100))

    action = Column(String(255))

    record_id = Column(String(50))

    timestamp = Column(DateTime, default=datetime.utcnow)
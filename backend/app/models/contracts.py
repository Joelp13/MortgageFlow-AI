from datetime import datetime
from typing import Any
from typing import Dict
from typing import List
from typing import Literal
from typing import Optional

from pydantic import BaseModel, Field
from app.models.enums import SourceType
from app.models.validation_models import ValidationSeverity


# ============================================================
# Generic Record
# (Directly parsed from JSON / PDF / Email)
# ============================================================

class RawWorkRequest(BaseModel):
    record_id: str = Field(alias="id")

    owner: str

    deadline: str

    category: str | None = None

    amount: float | None = None

    notes: str | None = None

    version: int = 1

    source_type: SourceType

    model_config = {
        "populate_by_name": True
    }


# ============================================================
# Mortgage Domain Model
# (Normalized Business Object)
# ============================================================

class MortgageApplication(BaseModel):
    application_id: str

    loan_officer: str

    mortgage_type: str

    loan_amount: float

    deadline: str

    application_notes: Optional[str] = None

    source_type: str


# ============================================================
# Intake → Orchestrator
# ============================================================

class IntakeOutput(BaseModel):
    request: RawWorkRequest


# ============================================================
# Orchestrator → Worker
# ============================================================

class WorkerInput(BaseModel):
    application: MortgageApplication


# ============================================================
# Worker Output
# ============================================================

class WorkerOutput(BaseModel):
    """
    AI recommendation together with structured facts
    extracted from the application.
    """

    #
    # Human readable
    #

    summary: str

    recommendation: Literal[
        "APPROVE",
        "REJECT",
        "REVIEW",
        "ABSTAIN",
    ]

    confidence: float = Field(
        ge=0,
        le=1,
    )

    risk_level: str

    comments: str

    #
    # Machine-verifiable facts
    #

    validated_application_id: str

    validated_loan_amount: float

    validated_deadline: str

    validated_loan_officer: str

# ============================================================
# Verifier Input
# ============================================================

class VerifierInput(BaseModel):
    original: MortgageApplication

    worker_output: WorkerOutput


# ============================================================
# Verifier Output
# ============================================================

class VerifierOutput(BaseModel):
    approved: bool

    verdict: Literal[
        "PASS",
        "FAIL",
        "NEEDS_HUMAN"
    ]

    reason: Optional[str] = None

    corrected_output: Optional[Dict[str, Any]] = None


# ============================================================
# Exception Queue
# ============================================================

class ExceptionRecord(BaseModel):
    """
    Represents an exception raised during orchestration.
    """

    record_id: str

    reason_code: str

    severity: ValidationSeverity

    message: str


# ============================================================
# Agent Trace
# ============================================================

class AgentTrace(BaseModel):

    run_id: str

    agent: str

    model: Optional[str] = None

    prompt_version: Optional[str] = None

    tokens_in: Optional[int] = None

    tokens_out: Optional[int] = None

    cost_usd: Optional[float] = None

    latency_ms: Optional[float] = None

    retries: int = 0

    status: str

    verdict: Optional[str] = None

    timestamp: datetime = Field(
        default_factory=datetime.utcnow
    )


# ============================================================
# LangGraph State
# ============================================================

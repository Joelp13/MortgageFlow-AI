from app.models.contracts import (
    AgentTrace,
    ExceptionRecord,
    MortgageApplication,
    RawWorkRequest,
    VerifierOutput,
    WorkerOutput,
)

from pydantic import BaseModel, Field

from typing import List, Optional
from app.models.llm_metrics import LLMMetrics


class WorkflowState(BaseModel):
    """
    Shared state passed between LangGraph nodes.
    """

    # Unique workflow execution
    run_id: str = ""

    # Unique mortgage/application record
    record_id: str = ""

    # Current workflow node
    current_agent: str = ""

    # Keeps audit events in order
    audit_sequence: int = 0

    # Original parsed request
    raw_request: Optional[RawWorkRequest] = None

    # Normalized mortgage application
    mortgage_application: Optional[MortgageApplication] = None

    # Worker response
    worker_output: Optional[WorkerOutput] = None

    # Worker LLM metrics
    worker_metrics: Optional[LLMMetrics] = None

    # Verifier response
    verifier_output: Optional[VerifierOutput] = None

    # Verifier LLM metrics
    verifier_metrics: Optional[LLMMetrics] = None

    # Validation or workflow exception
    exception: Optional[ExceptionRecord] = None

    # Runtime trace history
    traces: List[AgentTrace] = Field(default_factory=list)

    # Model selected by the orchestrator for the Worker
    worker_model: str = "llama-3.1-8b-instant"

    # Retry information
    retry_count: int = 0
    max_retries: int = 2

    # Prompt versions
    worker_prompt_version: str | None = None

    verifier_prompt_version: str | None = None

    # Workflow budget tracking
    workflow_cost_usd: float = 0.0

    workflow_tokens: int = 0

    max_workflow_cost_usd: float = 0.002

    max_workflow_tokens: int = 3000
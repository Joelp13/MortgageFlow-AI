from datetime import datetime

from app.models.contracts import ExceptionRecord
from app.models.validation_models import ValidationSeverity
from app.services.orchestration_service import OrchestrationService
from app.state.graph_state import WorkflowState


class OrchestratorAgent:
    """
    LangGraph node responsible for validation and normalization.
    """

    def __init__(self):
        self.service = OrchestrationService()

    def execute(
        self,
        state: WorkflowState,
    ) -> WorkflowState:

        state.current_agent = "Orchestrator"

        if state.raw_request is None:
            raise ValueError("WorkflowState.raw_request is required.")

        result = self.service.process(
            state.raw_request,
            {
                "pipeline_date": datetime(2026, 7, 1)
            },
        )

        if not result.should_continue:

            blocker = next(
                (
                    issue
                    for issue in result.validation.issues
                    if issue.severity == ValidationSeverity.BLOCKER
                ),
                None,
            )

            if blocker:

                state.exception = ExceptionRecord(
                    record_id=state.raw_request.record_id,
                    reason_code=blocker.reason_code.value,
                    severity=blocker.severity,
                    message=blocker.message,
                )

            return state

        state.mortgage_application = result.mortgage_application

        return state
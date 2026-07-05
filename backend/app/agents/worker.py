from app.services.worker_service import WorkerService
from app.state.graph_state import WorkflowState
from app.config.prompt_versions import WORKER_PROMPT_VERSION

class WorkerAgent:

    def __init__(self):

        self.service = WorkerService()

    def execute(
        self,
        state: WorkflowState,
    ) -> WorkflowState:

        state.current_agent = "Worker"

        state.worker_prompt_version = WORKER_PROMPT_VERSION

        if state.mortgage_application is None:
            raise ValueError(
                "MortgageApplication missing."
            )

        worker_output, metrics = self.service.process(
            application=state.mortgage_application,
            model=state.worker_model,
        )

        state.worker_output = worker_output

        state.worker_metrics = metrics

        return state
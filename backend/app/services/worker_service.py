from app.ai.ai_client import AIClient
from app.config.models import WORKER_MODEL
from app.models.contracts import (
    MortgageApplication,
    WorkerOutput,
)
from app.models.llm_metrics import LLMMetrics


class WorkerService:

    def __init__(self):

        self.client = AIClient()

    def process(
        self,
        application: MortgageApplication,
        model: str | None = None,
    ) -> tuple[WorkerOutput, LLMMetrics]:

        selected_model = model or WORKER_MODEL

        data, metrics = self.client.generate_json(
            prompt_file="worker.txt",
            prompt_data=(
                "Mortgage Application:\n"
                + application.model_dump_json(indent=2)
            ),
            model=selected_model,
        )

        return (
            WorkerOutput(**data),
            metrics,
        )
from app.ai.ai_client import AIClient
from app.config.models import VERIFIER_MODEL
from app.models.contracts import (
    MortgageApplication,
    WorkerOutput,
    VerifierOutput,
)
from app.models.llm_metrics import LLMMetrics


class VerifierService:
    """
    Independent AI verifier responsible for reviewing
    the Worker's recommendation.
    """

    def __init__(self):

        self.client = AIClient()

    def process(
        self,
        application: MortgageApplication,
        worker_output: WorkerOutput,
    ) -> tuple[VerifierOutput, LLMMetrics]:

        prompt_data = (
            "Mortgage Application:\n"
            + application.model_dump_json(indent=2)
            + "\n\nWorker Recommendation:\n"
            + worker_output.model_dump_json(indent=2)
        )

        data, metrics = self.client.generate_json(
            prompt_file="verifier.txt",
            prompt_data=prompt_data,
            model=VERIFIER_MODEL,
            temperature=0,
        )

        return (
            VerifierOutput(**data),
            metrics,
        )
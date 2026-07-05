
from app.config.prompt_versions import VERIFIER_PROMPT_VERSION
from app.models.contracts import VerifierOutput
from app.services.hallucination_detector import (
    HallucinationDetector,
)
from app.services.verifier_service import (
    VerifierService,
)
from app.state.graph_state import WorkflowState


class VerifierAgent:

    def __init__(self):

        self.service = VerifierService()

        self.detector = HallucinationDetector()

    def execute(
        self,
        state: WorkflowState,
    ) -> WorkflowState:

        state.current_agent = "Verifier"

        state.verifier_prompt_version = VERIFIER_PROMPT_VERSION

        if state.mortgage_application is None:
            raise ValueError(
                "MortgageApplication missing."
            )

        if state.worker_output is None:
            raise ValueError(
                "WorkerOutput missing."
            )

        #
        # Deterministic hallucination detection
        #

        issues = self.detector.check(
            state.mortgage_application,
            state.worker_output,
        )

        if issues:

            state.verifier_output = VerifierOutput(
                approved=False,
                verdict="FAIL",
                reason=(
                    "AGENT_HALLUCINATION: "
                    + "; ".join(issues)
                ),
                corrected_output=None,
            )

            print(
                "[Hallucination Detector] "
                + "; ".join(issues)
            )

            return state

        #
        # Call Verifier AI
        #

        verifier_output, metrics = self.service.process(
            state.mortgage_application,
            state.worker_output,
        )

        state.verifier_output = verifier_output

        state.verifier_metrics = metrics

        return state
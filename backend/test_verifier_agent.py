from app.agents.verifier import VerifierAgent
from app.models.contracts import (
    MortgageApplication,
    WorkerOutput,
)
from app.state.graph_state import WorkflowState


def main():

    state = WorkflowState(
        run_id="RUN-001",
        mortgage_application=MortgageApplication(
            application_id="REC-001",
            loan_officer="Joel",
            mortgage_type="ONBOARDING",
            loan_amount=850000,
            deadline="2026-08-15",
            application_notes="Standard mortgage application.",
            source_type="feed",
        ),
        worker_output=WorkerOutput(
            summary="Standard mortgage application with loan amount of $850,000 and deadline of 2026-08-15.",
            recommendation="APPROVE",
            confidence=0.95,
            risk_level="LOW",
            comments="Application is complete and meets standard requirements.",
        ),
    )

    agent = VerifierAgent()

    result = agent.execute(state)

    print("\n========== VERIFIER OUTPUT ==========\n")

    print(result.verifier_output)


if __name__ == "__main__":
    main()
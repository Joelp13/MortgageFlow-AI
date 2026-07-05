from app.agents.worker import WorkerAgent
from app.models.contracts import MortgageApplication
from app.state.graph_state import WorkflowState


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
)

agent = WorkerAgent()

result = agent.execute(state)

print()

print(result.worker_output)
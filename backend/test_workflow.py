from app.database.db import SessionLocal
from app.models.contracts import RawWorkRequest
from app.models.enums import SourceType
from app.state.graph_state import WorkflowState
from app.state.workflow import AgentWorkflow


def main():

    db = SessionLocal()

    try:

        workflow = AgentWorkflow(db)

        raw_request = RawWorkRequest(
            id="REC-001",
            owner="Joel Martin",
            deadline="2026-07-10",
            category="INTAKE",
            amount=500000.0,
            notes="Home loan application",
            source_type=SourceType.SEED,
        )

        state = WorkflowState(
            run_id="TEST-001",
            record_id="REC-001",
            raw_request=raw_request,
        )

        result = workflow.graph.invoke(state)

        print()
        print(result)

    finally:
        db.close()


if __name__ == "__main__":
    main()
import uuid

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.services.application_service import ApplicationService
from app.database.db import get_db
from app.models.contracts import RawWorkRequest
from app.state.graph_state import WorkflowState
from app.state.workflow import AgentWorkflow
from app.repositories.application_repository import ApplicationRepository

router = APIRouter(
    prefix="/applications",
    tags=["Applications"],
)


@router.post("/process")
def process_application(
    request: RawWorkRequest,
    db: Session = Depends(get_db),
):
    application_service = ApplicationService(db)

    application_service.create_application(request)
    workflow = AgentWorkflow(db)

    state = WorkflowState(
        run_id=str(uuid.uuid4()),
        record_id=request.record_id,
        raw_request=request,
    )

    result = workflow.graph.invoke(state)

    return result



@router.get("/")
def get_all_applications(
    db: Session = Depends(get_db),
):

    repository = ApplicationRepository(db)

    return repository.get_all()


@router.get("/{record_id}")
def get_application(
    record_id: str,
    db: Session = Depends(get_db),
):

    repository = ApplicationRepository(db)

    application = repository.get_by_record_id(record_id)

    if application is None:
        return {
            "message": "Application not found."
        }

    return application
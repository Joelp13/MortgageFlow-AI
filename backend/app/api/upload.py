import os
import shutil
import tempfile
import uuid

from fastapi import APIRouter
from fastapi import Depends
from fastapi import File
from fastapi import HTTPException
from fastapi import UploadFile
from sqlalchemy.orm import Session

from app.database.db import get_db
from app.services.intake_service import IntakeService
from app.state.graph_state import WorkflowState
from app.state.workflow import AgentWorkflow

router = APIRouter(
    prefix="/upload",
    tags=["Upload"],
)


@router.post("/")
async def upload_file(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):

    suffix = os.path.splitext(file.filename)[1]

    temp_file = tempfile.NamedTemporaryFile(
        delete=False,
        suffix=suffix,
    )

    try:

        with temp_file as buffer:
            shutil.copyfileobj(file.file, buffer)

        intake_service = IntakeService(db)

        intake_result = intake_service.process_file(
            temp_file.name
        )

        workflow_results = []

        for parser_result in intake_result.parser_results:

            workflow = AgentWorkflow(db)

            state = WorkflowState(
                run_id=str(uuid.uuid4()),
                record_id=parser_result.request.record_id,
                raw_request=parser_result.request,
            )

            result = workflow.graph.invoke(state)

            workflow_results.append(
                {
                    "record_id": result.get("record_id"),
                    "current_agent": result.get("current_agent"),
                }
            )

        return {
            "processed_records": intake_result.processed_records,
            "workflow_results": workflow_results,
            "warnings": intake_result.warnings,
            "errors": intake_result.errors,
        }

    except Exception as ex:

        raise HTTPException(
            status_code=500,
            detail=str(ex),
        )

    finally:

        file.file.close()

        if os.path.exists(temp_file.name):
            os.remove(temp_file.name)
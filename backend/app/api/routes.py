from fastapi import APIRouter

from app.api.applications import router as applications_router
from app.api.audit import router as audit_router
from app.api.traces import router as traces_router
from app.api.exceptions import router as exceptions_router
from app.api.approval import router as approval_router
from app.api.upload import router as upload_router
from app.api import health

api_router = APIRouter()

api_router.include_router(applications_router)
api_router.include_router(audit_router)
api_router.include_router(traces_router)
api_router.include_router(exceptions_router)
api_router.include_router(
    approval_router
)
api_router.include_router(upload_router)
api_router.include_router(
    health.router
)
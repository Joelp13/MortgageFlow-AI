from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


class ApplicationBase(BaseModel):
    record_id: str
    owner: str
    deadline: str
    category: Optional[str] = None
    amount: Optional[float] = None
    notes: Optional[str] = None
    version: int = 1
    source_type: str


class ApplicationCreate(ApplicationBase):
    pass


class ApplicationResponse(ApplicationBase):
    id: int
    normalized: bool
    status: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class ExceptionResponse(BaseModel):
    id: int
    record_id: str
    reason_code: str
    reason_class: str
    details: Optional[str] = None
    resolved: bool

    model_config = ConfigDict(from_attributes=True)


class HealthResponse(BaseModel):
    status: str
    environment: str
    version: str
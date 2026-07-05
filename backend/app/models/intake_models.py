from typing import List

from pydantic import BaseModel, Field

from app.models.parser_models import ParserResult


class IntakeResult(BaseModel):
    """
    Result returned by the Intake Service.
    """

    processed_records: int = 0

    parser_results: List[ParserResult] = Field(default_factory=list)

    warnings: List[str] = Field(default_factory=list)

    errors: List[str] = Field(default_factory=list)
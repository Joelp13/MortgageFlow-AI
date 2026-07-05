from pydantic import BaseModel

from app.models.contracts import MortgageApplication
from app.models.validation_models import ValidationResult


class OrchestrationResult(BaseModel):
    """
    Result returned by the orchestration layer.
    """

    validation: ValidationResult

    mortgage_application: MortgageApplication | None = None

    should_continue: bool
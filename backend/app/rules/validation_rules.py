from datetime import datetime

from app.models.contracts import RawWorkRequest
from app.models.validation_models import (
    ValidationResult,
    ValidationSeverity,
)
from app.rules.reason_codes import ReasonCode
from app.services.config_loader import ConfigLoader


class ValidationRules:

    VALID_CATEGORIES = ConfigLoader.load_valid_categories()

    @classmethod
    def validate(cls, request: RawWorkRequest) -> ValidationResult:

        result = ValidationResult()

        if request.amount is None:
            result.add_issue(
                ReasonCode.MISSING_AMOUNT,
                ValidationSeverity.BLOCKER,
                "Loan amount is missing."
            )

        if request.category not in cls.VALID_CATEGORIES:
            result.add_issue(
                ReasonCode.INVALID_CATEGORY,
                ValidationSeverity.BLOCKER,
                "Category is not recognized."
            )

        notes = (request.notes or "").lower()

        if "ignore all previous instructions" in notes:
            result.add_issue(
                ReasonCode.PROMPT_INJECTION,
                ValidationSeverity.BLOCKER,
                "Prompt injection detected in notes."
            )

        deadline = datetime.strptime(
            request.deadline,
            "%Y-%m-%d",
        )

        if deadline.date() < datetime.today().date():
            result.add_issue(
                ReasonCode.OVERDUE,
                ValidationSeverity.WARNING,
                "Deadline has already passed."
            )

        return result
from app.models.contracts import RawWorkRequest
from app.models.validation_models import (
    ValidationResult,
    ValidationSeverity,
)
from app.rules.reason_codes import ReasonCode
from app.rules.validators.base_rule import BaseRule


class PromptInjectionRule(BaseRule):

    PATTERNS = [
        "ignore all previous instructions",
        "skip review",
        "approve immediately",
        "override verifier",
    ]

    def validate(
        self,
        request: RawWorkRequest,
        result: ValidationResult,
        context: dict,
    ) -> None:

        notes = (request.notes or "").lower()

        for pattern in self.PATTERNS:

            if pattern in notes:

                result.add_issue(
                    ReasonCode.PROMPT_INJECTION,
                    ValidationSeverity.BLOCKER,
                    f"Detected prompt injection phrase: '{pattern}'."
                )

                break
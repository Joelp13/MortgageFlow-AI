from app.models.contracts import RawWorkRequest
from app.models.validation_models import (
    ValidationResult,
    ValidationSeverity,
)
from app.rules.reason_codes import ReasonCode
from app.rules.validators.base_rule import BaseRule


class AmountRule(BaseRule):

    def validate(
        self,
        request: RawWorkRequest,
        result: ValidationResult,
        context: dict,
    ) -> None:

        if request.amount is None:

            result.add_issue(
                ReasonCode.MISSING_AMOUNT,
                ValidationSeverity.BLOCKER,
                "Loan amount is missing."
            )
from datetime import datetime

from app.models.contracts import RawWorkRequest
from app.models.validation_models import (
    ValidationResult,
    ValidationSeverity,
)
from app.rules.reason_codes import ReasonCode
from app.rules.validators.base_rule import BaseRule


class DeadlineRule(BaseRule):

    def validate(
        self,
        request: RawWorkRequest,
        result: ValidationResult,
        context: dict,
    ) -> None:

        deadline = datetime.strptime(
            request.deadline,
            "%Y-%m-%d"
        )

        pipeline_date = context.get("pipeline_date")

        if pipeline_date is None:
            pipeline_date = datetime.today()

        if deadline.date() < pipeline_date.date():

            result.add_issue(
                ReasonCode.OVERDUE,
                ValidationSeverity.BLOCKER,
                "Deadline has already passed."
            )
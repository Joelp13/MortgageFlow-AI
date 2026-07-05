from app.models.contracts import RawWorkRequest
from app.models.validation_models import (
    ValidationResult,
    ValidationSeverity,
)
from app.rules.reason_codes import ReasonCode
from app.rules.validators.base_rule import BaseRule
from app.services.config_loader import ConfigLoader


class CategoryRule(BaseRule):

    VALID_CATEGORIES = ConfigLoader.load_valid_categories()

    def validate(
        self,
        request: RawWorkRequest,
        result: ValidationResult,
        context: dict,
    ) -> None:

        if request.category not in self.VALID_CATEGORIES:

            result.add_issue(
                ReasonCode.INVALID_CATEGORY,
                ValidationSeverity.BLOCKER,
                "Category is not recognised."
            )
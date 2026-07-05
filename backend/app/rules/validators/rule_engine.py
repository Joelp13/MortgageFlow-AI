from app.models.contracts import RawWorkRequest
from app.models.validation_models import ValidationResult

from .amount_rule import AmountRule
from .category_rule import CategoryRule
from .deadline_rule import DeadlineRule
from .prompt_injection_rule import PromptInjectionRule


class RuleEngine:

    def __init__(self):

        self.rules = [
            AmountRule(),
            CategoryRule(),
            DeadlineRule(),
            PromptInjectionRule(),
        ]

    def validate(
        self,
        request: RawWorkRequest,
        context: dict,
    ) -> ValidationResult:

        result = ValidationResult()

        for rule in self.rules:

            rule.validate(
                request,
                result,
                context,
            )

        return result
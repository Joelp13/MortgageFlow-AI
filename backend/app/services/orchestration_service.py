from app.models.contracts import (
    RawWorkRequest,
    MortgageApplication,
)
from app.models.validation_models import ValidationResult
from app.rules.validators.rule_engine import RuleEngine
from app.services.normalization_service import NormalizationService
from app.models.orchestration_models import OrchestrationResult


class OrchestrationService:
    """
    Executes validation and normalization for a work request.
    """

    def __init__(self):

        self.rule_engine = RuleEngine()

        self.normalizer = NormalizationService()

    def process(
        self,
        request: RawWorkRequest,
        context: dict,
    ) -> OrchestrationResult:

        validation = self.rule_engine.validate(
            request,
            context,
        )

        blocker_found = any(
            issue.severity.value == "BLOCKER"
            for issue in validation.issues
        )

        if blocker_found:

            return OrchestrationResult(
                validation=validation,
                mortgage_application=None,
                should_continue=False,
            )

        application = self.normalizer.normalize(request)

        return OrchestrationResult(
            validation=validation,
            mortgage_application=application,
            should_continue=True,
        )

from abc import ABC, abstractmethod
from typing import Any

from app.models.contracts import RawWorkRequest
from app.models.validation_models import ValidationResult


class BaseRule(ABC):
    """
    Base class implemented by every validation rule.
    """

    @abstractmethod
    def validate(
        self,
        request: RawWorkRequest,
        result: ValidationResult,
        context: dict[str, Any],
    ) -> None:
        """
        Validate the request and append issues to ValidationResult.
        """
        raise NotImplementedError
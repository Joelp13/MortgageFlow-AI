from enum import Enum
from typing import List

from pydantic import BaseModel, Field

from app.rules.reason_codes import ReasonCode


class ValidationSeverity(str, Enum):
    INFO = "INFO"
    WARNING = "WARNING"
    BLOCKER = "BLOCKER"


class ValidationIssue(BaseModel):
    """
    Represents one validation issue.
    """

    reason_code: ReasonCode

    severity: ValidationSeverity

    message: str


class ValidationResult(BaseModel):
    """
    Complete validation result for one record.
    """

    valid: bool = True

    issues: List[ValidationIssue] = Field(default_factory=list)

    def add_issue(
        self,
        reason_code: ReasonCode,
        severity: ValidationSeverity,
        message: str,
    ):

        self.valid = False

        self.issues.append(
            ValidationIssue(
                reason_code=reason_code,
                severity=severity,
                message=message,
            )
        )
from datetime import datetime

from app.models.contracts import RawWorkRequest
from app.models.enums import SourceType
from app.services.orchestration_service import OrchestrationService


request = RawWorkRequest(
    record_id="REC-100",
    owner="Joel",
    deadline="2026-08-15",
    category="ONBOARDING",
    amount=850000,
    notes="Normal mortgage application.",
    version=1,
    source_type=SourceType.FEED,
)

service = OrchestrationService()

result = service.process(
    request,
    {
        "pipeline_date": datetime(2026, 7, 1)
    },
)

print("\nValidation:")
print(result.validation)

print("\nShould Continue:")
print(result.should_continue)

print("\nMortgage Application:")
print(result.mortgage_application)
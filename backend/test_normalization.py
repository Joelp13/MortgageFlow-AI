from app.models.contracts import RawWorkRequest
from app.models.enums import SourceType
from app.services.normalization_service import (
    NormalizationService,
)

request = RawWorkRequest(
    record_id="REC-001",
    owner="Joel",
    deadline="2026-07-15",
    category="ONBOARDING",
    amount=5000,
    notes="Test normalization.",
    version=1,
    source_type=SourceType.FEED,
)

service = NormalizationService()

application = service.normalize(request)

print()

print(application)
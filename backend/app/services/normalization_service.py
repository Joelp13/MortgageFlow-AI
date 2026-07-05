from app.models.contracts import (
    MortgageApplication,
    RawWorkRequest,
)
from app.services.config_loader import ConfigLoader


class NormalizationService:
    """
    Converts a RawWorkRequest into a MortgageApplication
    using the declarative mapping file.
    """

    def __init__(self):
        self.mapping = ConfigLoader.load_mapping()

    def normalize(
        self,
        request: RawWorkRequest,
    ) -> MortgageApplication:

        request_data = request.model_dump()

        normalized = {}

        for source_field, target_field in self.mapping.items():

            normalized[target_field] = request_data.get(source_field)

        return MortgageApplication(**normalized)
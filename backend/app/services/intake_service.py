from app.models.intake_models import IntakeResult
from app.services.application_service import ApplicationService
from app.services.parsers.parser_factory import ParserFactory


class IntakeService:
    """
    Responsible for ingesting files into the system.
    """

    def __init__(self, db):
        self.application_service = ApplicationService(db)

    def process_file(self, file_path: str) -> IntakeResult:

        parser_results = ParserFactory.parse(file_path)

        result = IntakeResult()

        for parser_result in parser_results:

            request = parser_result.request

            self.application_service.create_or_version_application(
                request
            )

            result.processed_records += 1

            result.parser_results.append(parser_result)

        return result
from pathlib import Path

from app.models.enums import SourceType
from app.models.parser_models import ParserResult
from app.services.parsers.email_parser import EmailParser
from app.services.parsers.json_parser import JSONParser
from app.services.parsers.pdf_parser import PDFParser


class ParserFactory:
    """
    Factory responsible for selecting the correct parser
    and parsing the supplied file.
    """

    _PARSERS = {
        ".json": (JSONParser, SourceType.FEED),
        ".pdf": (PDFParser, SourceType.PDF),
        ".eml": (EmailParser, SourceType.EMAIL),
    }

    @classmethod
    def parse(cls, file_path: str) -> list[ParserResult]:
        extension = Path(file_path).suffix.lower()

        parser_info = cls._PARSERS.get(extension)

        if parser_info is None:
            raise ValueError(
                f"No parser registered for extension '{extension}'."
            )

        parser_class, source_type = parser_info

        parser = parser_class()

        return parser.parse(
            file_path=file_path,
            source_type=source_type,
        )
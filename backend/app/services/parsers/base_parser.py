from abc import ABC, abstractmethod

from app.models.parser_models import ParserResult


class BaseParser(ABC):

    @abstractmethod
    def parse(
        self,
        file_path: str,
        source_type: str
    ) -> list[ParserResult]:
        """
        Parse one input source into one or more ParserResults.
        """
        raise NotImplementedError
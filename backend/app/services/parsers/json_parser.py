import json

from app.models.contracts import RawWorkRequest
from app.models.enums import SourceType
from app.models.parser_models import ParserResult
from app.services.parsers.base_parser import BaseParser


class JSONParser(BaseParser):

    def parse(
        self,
        file_path: str,
        source_type: str
    ) -> list[ParserResult]:

        with open(file_path, "r", encoding="utf-8") as file:
            records = json.load(file)

        if not isinstance(records, list):
            raise ValueError("feed.json must contain a list of records.")

        results = []

        for record in records:

            request = RawWorkRequest(
                **record,
                source_type=SourceType.FEED
            )

            results.append(
                ParserResult(
                    request=request,
                    parser_name="JSONParser",
                    warnings=[]
                )
            )

        return results
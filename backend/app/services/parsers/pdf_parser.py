from pypdf import PdfReader

from app.models.contracts import RawWorkRequest
from app.models.enums import SourceType
from app.models.parser_models import ParserResult
from app.services.parsers.base_parser import BaseParser


class PDFParser(BaseParser):

    def parse(
        self,
        file_path: str,
        source_type: str
    ) -> list[ParserResult]:

        reader = PdfReader(file_path)

        text = ""

        for page in reader.pages:
            extracted = page.extract_text()

            if extracted:
                text += extracted + "\n"

        values = {}

        for line in text.splitlines():

            if ":" not in line:
                continue

            key, value = line.split(":", 1)

            values[key.strip().lower()] = value.strip()

        request = RawWorkRequest(
            id=values["id"],
            owner=values["owner"],
            deadline=values["deadline"],
            category=values.get("category"),
            amount=float(values["amount"]) if values.get("amount") else None,
            notes=values.get("notes"),
            version=int(values.get("version", 1)),
            source_type=SourceType.PDF
        )

        return [
            ParserResult(
                request=request,
                parser_name="PDFParser"
            )
        ]
from email import policy
from email.parser import BytesParser

from app.models.contracts import RawWorkRequest
from app.models.enums import SourceType
from app.models.parser_models import ParserResult
from app.services.parsers.base_parser import BaseParser


class EmailParser(BaseParser):

    def parse(
        self,
        file_path: str,
        source_type: str
    ) -> list[ParserResult]:

        with open(file_path, "rb") as f:
            message = BytesParser(policy=policy.default).parse(f)

        body = message.get_body(preferencelist=("plain"))

        if body:
            text = body.get_content()
        else:
            text = message.get_payload()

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
            source_type=SourceType.EMAIL
        )

        return [
            ParserResult(
                request=request,
                parser_name="EmailParser"
            )
        ]
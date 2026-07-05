from typing import List

from pydantic import BaseModel, Field

from app.models.contracts import RawWorkRequest


class ParserResult(BaseModel):
    """
    Standard output returned by every parser.
    """

    request: RawWorkRequest

    parser_name: str

    warnings: List[str] = Field(default_factory=list)
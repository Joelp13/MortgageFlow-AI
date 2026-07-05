from enum import Enum


class SourceType(str, Enum):
    """
    Origin of the incoming work request.
    """

    FEED = "feed"

    PDF = "pdf"

    EMAIL = "eml"

    UPLOAD = "upload"

    SEED = "seed"
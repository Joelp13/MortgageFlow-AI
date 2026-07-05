import json
from pathlib import Path


class ConfigLoader:
    """
    Loads JSON configuration files used by the orchestration layer.
    """

    BASE_DIR = Path(__file__).resolve().parent.parent

    @classmethod
    def load_mapping(cls):

        mapping_file = (
            cls.BASE_DIR /
            "mappings" /
            "mortgage_mapping.json"
        )

        with open(mapping_file, "r", encoding="utf-8") as file:
            return json.load(file)

    @classmethod
    def load_valid_categories(cls):

        categories_file = (
            cls.BASE_DIR /
            "rules" /
            "valid_categories.json"
        )

        with open(categories_file, "r", encoding="utf-8") as file:
            return set(json.load(file))
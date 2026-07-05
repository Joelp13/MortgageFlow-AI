from pathlib import Path


class PromptLoader:

    BASE_DIR = Path(__file__).resolve().parent.parent

    @classmethod
    def load(cls, filename: str) -> str:

        path = cls.BASE_DIR / "prompts" / filename

        with open(path, "r", encoding="utf-8") as f:
            return f.read()
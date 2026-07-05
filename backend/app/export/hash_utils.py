import hashlib
import json
from pathlib import Path
from typing import Any


class HashUtils:
    """
    Utility methods for generating deterministic SHA-256 hashes.

    Uses canonical JSON serialization so hashes remain stable
    across executions and match the verifier's expectations.
    """

    @staticmethod
    def canonical_json(data: Any) -> bytes:
        """
        Serialize an object using deterministic JSON formatting.
        """

        return json.dumps(
            data,
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=False,
        ).encode("utf-8")

    @staticmethod
    def sha256_json(data: Any) -> str:
        """
        Generate a SHA-256 hash for any JSON-serializable object.
        """

        digest = hashlib.sha256(
            HashUtils.canonical_json(data)
        ).hexdigest()

        return f"sha256:{digest}"

    @staticmethod
    def sha256_bytes(data: bytes) -> str:
        """
        Generate a SHA-256 hash for raw bytes.
        """

        digest = hashlib.sha256(data).hexdigest()

        return f"sha256:{digest}"

    @staticmethod
    def sha256_text(text: str) -> str:
        """
        Generate a SHA-256 hash for text.
        """

        return HashUtils.sha256_bytes(
            text.encode("utf-8")
        )

    @staticmethod
    def sha256_file(file_path: str | Path) -> str:
        """
        Generate a SHA-256 hash for a file.
        """

        path = Path(file_path)

        digest = hashlib.sha256()

        with path.open("rb") as file:

            while chunk := file.read(8192):

                digest.update(chunk)

        return f"sha256:{digest.hexdigest()}"
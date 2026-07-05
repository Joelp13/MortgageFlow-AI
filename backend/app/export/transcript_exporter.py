import json
from pathlib import Path
from typing import Any

from app.export.hash_utils import HashUtils


class TranscriptExporter:
    """
    Exports AI agent transcripts into individual JSON files.

    Each transcript contains:
    - agent
    - prompt version
    - model
    - raw response
    - hashes required for audit verification
    """

    def __init__(self, output_directory: str = "out/transcripts"):

        self.output_directory = Path(output_directory)
        self.output_directory.mkdir(
            parents=True,
            exist_ok=True,
        )

    def export(
        self,
        *,
        agent: str,
        record_id: str,
        response: Any,
        delivered_fields: dict,
        model: str | None = None,
        prompt_version: str | None = None,
    ) -> dict:
        """
        Export a single transcript.

        Returns metadata that will later be embedded
        into audit.json.
        """

        #
        # Normalize response
        #

        if hasattr(response, "model_dump"):
            response_data = response.model_dump()

        elif isinstance(response, dict):
            response_data = response

        else:
            response_data = json.loads(
                json.dumps(response, default=str)
            )

        #
        # Compute hashes
        #

        response_hash = HashUtils.sha256_json(
            response_data
        )

        delivered_fields_hash = HashUtils.sha256_json(
            delivered_fields
        )

        #
        # Transcript object
        #

        transcript = {
            "record_id": record_id,
            "agent": agent,
            "model": model,
            "prompt_version": prompt_version,
            "response": response_data,
            "response_hash": response_hash,
            "delivered_fields": delivered_fields,
            "delivered_fields_hash": delivered_fields_hash,
        }

        #
        # Hash entire transcript
        #

        transcript_hash = HashUtils.sha256_json(
            transcript
        )

        transcript["transcript_hash"] = transcript_hash

        #
        # Filename
        #

        filename = (
            transcript_hash
            .replace("sha256:", "")
            + ".json"
        )

        file_path = (
            self.output_directory
            / filename
        )

        #
        # Save transcript
        #

        with file_path.open(
            "w",
            encoding="utf-8",
        ) as file:

            json.dump(
                transcript,
                file,
                indent=2,
                ensure_ascii=False,
            )

        #
        # Metadata returned to AuditExporter
        #

        return {
            "agent": agent,
            "transcript_path": str(file_path),
            "transcript_hash": transcript_hash,
            "response_hash": response_hash,
            "delivered_fields_hash": delivered_fields_hash,
        }
import json


class LLMResponseParser:
    """
    Utility for parsing LLM JSON responses.

    Handles:
    - Markdown code fences
    - Empty responses
    - Invalid JSON
    """

    @staticmethod
    def parse_json_response(response: str) -> dict:

        if not response:
            raise ValueError("LLM returned an empty response.")

        response = response.strip()

        # Remove Markdown code fences
        if response.startswith("```"):
            lines = response.splitlines()

            lines = [
                line
                for line in lines
                if not line.strip().startswith("```")
            ]

            response = "\n".join(lines).strip()

        try:
            return json.loads(response)

        except json.JSONDecodeError as e:

            raise ValueError(
                f"Failed to parse LLM JSON response:\n{response}"
            ) from e
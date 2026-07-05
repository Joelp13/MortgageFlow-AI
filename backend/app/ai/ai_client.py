import time

from app.services.model_router import ModelRouter
from app.services.prompt_loader import PromptLoader
from app.services.llm_metrics_service import LLMMetricsService
from app.utils.llm_response_parser import LLMResponseParser


class AIClient:
    """
    Shared AI infrastructure for all agents.

    Handles:
    - Prompt loading
    - Model routing
    - Response parsing
    - Runtime metrics
    """

    def __init__(self):

        self.router = ModelRouter()

        self.metrics_service = LLMMetricsService()

    def generate_json(
        self,
        prompt_file: str,
        prompt_data: str,
        model: str,
        temperature: float = 0,
    ):

        prompt = (
            PromptLoader.load(prompt_file)
            + "\n\n"
            + prompt_data
        )

        #
        # Measure latency
        #

        start = time.perf_counter()

        response = self.router.generate(
            prompt=prompt,
            model=model,
            temperature=temperature,
            response_format="json",
        )

        elapsed_ms = (
            time.perf_counter() - start
        ) * 1000

        #
        # Parse JSON
        #

        content = response.choices[0].message.content

        parsed = LLMResponseParser.parse_json_response(
            content
        )

        #
        # Token usage
        #

        usage = getattr(
            response,
            "usage",
            None,
        )

        prompt_tokens = (
            usage.prompt_tokens
            if usage
            else 0
        )

        completion_tokens = (
            usage.completion_tokens
            if usage
            else 0
        )

        metrics = self.metrics_service.calculate(
            model=model,
            prompt_tokens=prompt_tokens,
            completion_tokens=completion_tokens,
            latency_ms=elapsed_ms,
        )

        return parsed, metrics
from app.models.llm_metrics import LLMMetrics


class LLMMetricsService:
    """
    Estimates token usage and cost for LLM calls.
    """

    #
    # Approximate pricing.
    # Replace with actual Groq pricing if needed.
    #

    MODEL_PRICING = {

        "llama-3.1-8b-instant": {
            "input": 0.05,
            "output": 0.08,
        },

        "llama-3.3-70b-versatile": {
            "input": 0.59,
            "output": 0.79,
        },
    }

    def calculate(

        self,

        model: str,

        prompt_tokens: int,

        completion_tokens: int,

        latency_ms: float,

    ) -> LLMMetrics:

        pricing = self.MODEL_PRICING.get(

            model,

            self.MODEL_PRICING[
                "llama-3.1-8b-instant"
            ],

        )

        cost = (

            prompt_tokens
            * pricing["input"]

            +

            completion_tokens
            * pricing["output"]

        ) / 1_000_000

        return LLMMetrics(

            tokens_in=prompt_tokens,

            tokens_out=completion_tokens,

            total_tokens=(
                prompt_tokens
                + completion_tokens
            ),

            latency_ms=latency_ms,

            estimated_cost_usd=round(
                cost,
                6,
            ),

        )
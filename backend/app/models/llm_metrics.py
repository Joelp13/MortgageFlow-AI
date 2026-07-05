from pydantic import BaseModel


class LLMMetrics(BaseModel):
    """
    Runtime metrics collected for an LLM invocation.
    """

    tokens_in: int = 0

    tokens_out: int = 0

    total_tokens: int = 0

    latency_ms: float = 0

    estimated_cost_usd: float = 0
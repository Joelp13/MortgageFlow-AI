from datetime import datetime

from app.models.entities import AgentTrace
from app.repositories.trace_repository import TraceRepository


class TraceService:
    """
    Records the execution trace of every AI agent.
    """

    def __init__(self, db):
        self.repository = TraceRepository(db)

    def record(
        self,
        run_id: str,
        record_id: str,
        agent: str,
        status: str,
        verdict: str | None = None,
        model: str | None = None,
        prompt_version: str | None = None,
        latency_ms: float | None = None,
        tokens_in: int | None = None,
        tokens_out: int | None = None,
        cost_usd: float = 0.0,
        retries: int = 0,
    ):

        trace = AgentTrace(
            run_id=run_id,
            record_id=record_id,
            agent=agent,
            model=model,
            prompt_version=prompt_version,
            latency_ms=latency_ms,
            tokens_in=tokens_in,
            tokens_out=tokens_out,
            cost_usd=cost_usd,
            retries=retries,
            status=status,
            verdict=verdict,
            timestamp=datetime.utcnow(),
        )

        return self.repository.add(trace)
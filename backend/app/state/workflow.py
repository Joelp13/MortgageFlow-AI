from langgraph.graph import END
from langgraph.graph import START
from langgraph.graph import StateGraph

from app.agents.orchestrator import OrchestratorAgent
from app.agents.worker import WorkerAgent
from app.agents.verifier import VerifierAgent
from app.state.graph_state import WorkflowState
from app.services.trace_service import TraceService
from app.services.exception_service import ExceptionService
from app.services.audit import AuditService
from app.services.application_service import ApplicationService
from app.services.model_router import ModelRouter
from app.agents.retry import RetryAgent
from app.models.contracts import ExceptionRecord
from app.models.validation_models import ValidationSeverity
from app.services.budget_service import BudgetService


class AgentWorkflow:

    def __init__(self, db):

        self.db = db

        self.builder = StateGraph(WorkflowState)

        # Infrastructure Services
        self.trace_service = TraceService(db)
        self.exception_service = ExceptionService(db)
        self.audit_service = AuditService(db)
        self.application_service = ApplicationService(db)
        self.model_router = ModelRouter()
        self.budget_service = BudgetService()
        # AI Agents
        self.orchestrator_agent = OrchestratorAgent()
        self.worker_agent = WorkerAgent()
        self.verifier_agent = VerifierAgent()
        self.retry_agent = RetryAgent()

        self._register_nodes()
        self._register_edges()

        self.graph = self.builder.compile()



    # ---------------------------------------------------------
    # Helper Methods
    # ---------------------------------------------------------

    def _audit(
        self,
        state: WorkflowState,
        actor: str,
        action: str,
    ):

        state.audit_sequence += 1

        self.audit_service.record(
            record_id=state.record_id,
            actor=actor,
            action=action,
            sequence=state.audit_sequence,
        )

    def _trace(
        self,
        state: WorkflowState,
        agent: str,
        status: str,
        verdict: str | None = None,
        model: str | None = None,
        latency_ms: float | None = None,
    ):

    #
    # Select metrics based on agent
    #

        metrics = None

        if agent == "Worker":
            metrics = state.worker_metrics

        elif agent == "Verifier":
            metrics = state.verifier_metrics
    

    #
    # Select prompt version
    #

        prompt_version = None

        if agent == "Worker":

            prompt_version = state.worker_prompt_version

        elif agent == "Verifier":

            prompt_version = state.verifier_prompt_version

    #
    # Override values with collected metrics
    #

        if metrics is not None:

            latency_ms = metrics.latency_ms

            tokens_in = metrics.tokens_in

            tokens_out = metrics.tokens_out

            cost_usd = metrics.estimated_cost_usd

            #
            # Update workflow totals
            #

            # state.workflow_cost_usd += metrics.estimated_cost_usd

            # state.workflow_tokens += metrics.total_tokens

        else:

            tokens_in = None

            tokens_out = None

            cost_usd = None

    #
    # Record trace
    #

        self.trace_service.record(
        run_id=state.run_id,
        record_id=state.record_id,
        agent=agent,
        status=status,
        verdict=verdict,
        model=model,
        prompt_version=prompt_version,
        latency_ms=latency_ms,
        tokens_in=tokens_in,
        tokens_out=tokens_out,
        cost_usd=cost_usd,
        retries=state.retry_count,
    )
    

    #
    # Enforce workflow budget
    #

        budget_ok, reason = self.budget_service.check_budget(
            state
        )

        if not budget_ok:

            print(
                f"[Budget Service] {reason}"
            )

            state.exception = ExceptionRecord(
                record_id=state.record_id,
                reason_code="BUDGET_EXCEEDED",
                severity=ValidationSeverity.BLOCKER,
                message=reason,
            )
        
            self.trace_service.record(
    run_id=state.run_id,
    record_id=state.record_id,
    agent="Budget Service",
    model=None,
    prompt_version=None,
    latency_ms=0,
    tokens_in=0,
    tokens_out=0,
    cost_usd=state.workflow_cost_usd,
    retries=state.retry_count,
    status="FAILED",
    verdict="BUDGET_EXCEEDED",
)
        else:
            self.trace_service.record(
    run_id=state.run_id,
    record_id=state.record_id,
    agent="Budget Service",
    model=None,
    prompt_version=None,
    latency_ms=0,
    tokens_in=0,
    tokens_out=0,
    cost_usd=state.workflow_cost_usd,
    retries=state.retry_count,
    status="SUCCESS",
    verdict="WITHIN_BUDGET",
)   

    def _persist_exception(
        self,
        state: WorkflowState,
    ):

        if state.exception is not None:
            self.exception_service.record(state.exception)

    # ---------------------------------------------------------
    # Register Nodes
    # ---------------------------------------------------------

    def _register_nodes(self):

        self.builder.add_node(
            "intake",
            self.intake_node,
        )

        self.builder.add_node(
            "orchestrator",
            self.orchestrator_node,
        )

        self.builder.add_node(
            "worker",
            self.worker_node,
        )

        self.builder.add_node(
            "verifier",
            self.verifier_node,
        )

        self.builder.add_node(
            "retry",
            self.retry_node,
        )

        self.builder.add_node(
            "approval",
            self.approval_node,
        )

        self.builder.add_node(
            "exception_queue",
            self.exception_node,
        )

    # ---------------------------------------------------------
    # Register Edges
    # ---------------------------------------------------------

    def _register_edges(self):

        self.builder.add_edge(
        START,
        "intake",
    )

        self.builder.add_edge(
        "intake",
        "orchestrator",
    )

    # Conditional routing after Orchestrator
        self.builder.add_conditional_edges(
        "orchestrator",
        self.orchestrator_router,
        {
            "worker": "worker",
            "exception": "exception_queue",
        },
    )

        self.builder.add_conditional_edges(
            "worker",
            self.worker_router,
                {
                "verifier": "verifier",
                "exception": "exception_queue",
            },
        )   

    # Conditional routing after Verifier
        self.builder.add_conditional_edges(
            "verifier",
            self.verifier_router,
            {
                "approval": "approval",
                "retry": "retry",
                "exception": "exception_queue",
            },
        )

        self.builder.add_edge(
            "retry",
            "worker",
        )

        self.builder.add_edge(
        "approval",
        END,
    )

        self.builder.add_edge(
        "exception_queue",
        END,
    )
    # ---------------------------------------------------------
    # Routers
    # ---------------------------------------------------------

    def orchestrator_router(
        self,
        state: WorkflowState,
    ):

        if state.exception is not None:
            return "exception"

        return "worker"

    def verifier_router(
        self,
        state: WorkflowState,
    ):

    #
    # Budget exceeded
    #

        if (
            state.exception is not None
            and state.exception.reason_code == "BUDGET_EXCEEDED"
        ):
            return "exception"

    #
    # Verifier failed before producing output
    #

        if state.verifier_output is None:
            return "exception"

    #
    # Successful verification
    #

        if state.verifier_output.verdict == "PASS":
            return "approval"

    #
    # Retry while budget remains
    #

        if state.retry_count < state.max_retries:
            return "retry"

    #
    # Retry budget exhausted
    #

        state.exception = ExceptionRecord(
            record_id=state.record_id,
            reason_code="BUDGET_EXCEEDED",
            severity=ValidationSeverity.BLOCKER,
            message=(
                f"Maximum retry budget "
                f"({state.max_retries}) exceeded."
            ),
        )

        return "exception"

    def worker_router(
        self,
        state: WorkflowState,
    ):

    #
    # Budget or runtime exception
    #

        if state.exception is not None:
            return "exception"

    #
    # Continue normally
    #

        return "verifier"

    # ---------------------------------------------------------
    # Intake Agent
    # ---------------------------------------------------------

    def intake_node(
        self,
        state: WorkflowState,
    ):

        print("\n========== Intake Agent ==========")

        state.current_agent = "Intake"

        try:

            # Audit Start
            self._audit(
                state,
                actor="Intake",
                action="Intake started",
            )

            # Trace Start
            self._trace(
                state,
                agent="Intake",
                status="STARTED",
            )

            # Intake currently only initializes workflow state

            # Trace Success
            self._trace(
                state,
                agent="Intake",
                status="SUCCESS",
            )

            # Audit Complete
            self._audit(
                state,
                actor="Intake",
                action="Intake completed",
            )

            return state

        except Exception as ex:

            print(f"Intake failed: {ex}")

            self._trace(
                state,
                agent="Intake",
                status="FAILED",
            )

            self._audit(
                state,
                actor="Intake",
                action=f"Intake failed: {str(ex)}",
            )

            raise

    # ---------------------------------------------------------
    # Orchestrator Agent
    # ---------------------------------------------------------

    def orchestrator_node(
        self,
        state: WorkflowState,
    ):

        print("\n========== Orchestrator Agent ==========")

        state.current_agent = "Orchestrator"

        try:

            # Audit Start
            self._audit(
                state,
                actor="Orchestrator",
                action="Validation and normalization started",
            )

            # Trace Start
            self._trace(
                state,
                agent="Orchestrator",
                status="STARTED",
            )

            # Execute Orchestrator
            state = self.orchestrator_agent.execute(state)
            # Select the Worker model based on application complexity
            state.worker_model = self.model_router.choose_model(state)

            self._audit(
                state,
                actor="Model Router",
                action=f"Selected worker model: {state.worker_model}",
            )

            # Validation failed
            if state.exception is not None:

                # Do NOT persist here.
                # Persistence is handled by the Exception node.

                self._trace(
                    state,
                    agent="Orchestrator",
                    status="FAILED",
                )

                self._audit(
                    state,
                    actor="Orchestrator",
                    action=f"Validation failed: {state.exception.reason_code}",
                )

                return state

            # Trace Success
            self._trace(
                state,
                agent="Orchestrator",
                status="SUCCESS",
            )

            # Audit Success
            self._audit(
                state,
                actor="Orchestrator",
                action="Validation and normalization completed",
            )

            return state

        except Exception as ex:

            print(f"Orchestrator failed: {ex}")

            self._trace(
                state,
                agent="Orchestrator",
                status="FAILED",
            )

            self._audit(
                state,
                actor="Orchestrator",
                action=f"Runtime exception: {str(ex)}",
            )

            raise

    # ---------------------------------------------------------
    # Worker Agent
    # ---------------------------------------------------------

    def worker_node(
        self,
        state: WorkflowState,
    ):

        print("\n========== Worker Agent ==========")

        state.current_agent = "Worker"

        try:

            # Audit Start
            self._audit(
                state,
                actor="Worker",
                action="AI recommendation started",
            )

            # Trace Start
            self._trace(
                state,
                agent="Worker",
                status="STARTED",
            )

            # Execute Worker
            state = self.worker_agent.execute(state)

            if state.worker_metrics is not None:

                state.workflow_cost_usd += (
                    state.worker_metrics.estimated_cost_usd
                )

                state.workflow_tokens += (
                    state.worker_metrics.total_tokens
                )

            # Trace Success
            self._trace(
                state,
                agent="Worker",
                status="SUCCESS",
                model=state.worker_model,
            )

            # Audit Success
            self._audit(
                state,
                actor="Worker",
                action="AI recommendation completed",
            )

            return state

        except Exception as ex:

            print(f"Worker failed: {ex}")

            # Trace Failure
            self._trace(
                state,
                agent="Worker",
                status="FAILED",
                model=state.worker_model,
            )

            # Audit Failure
            self._audit(
                state,
                actor="Worker",
                action=f"Runtime exception: {str(ex)}",
            )

            raise

    # ---------------------------------------------------------
    # Verifier Agent
    # ---------------------------------------------------------

    def verifier_node(
        self,
        state: WorkflowState,
    ):

        print("\n========== Verifier Agent ==========")

        state.current_agent = "Verifier"

        try:

            # Audit Start
            self._audit(
                state,
                actor="Verifier",
                action="Independent AI verification started",
            )

            # Trace Start
            self._trace(
                state,
                agent="Verifier",
                status="STARTED",
                model="llama-3.3-70b-versatile",
            )

            # Execute Verifier
            state = self.verifier_agent.execute(state)
            
            if state.verifier_metrics is not None:

                state.workflow_cost_usd += (
                    state.verifier_metrics.estimated_cost_usd
                )

                state.workflow_tokens += (
                    state.verifier_metrics.total_tokens
                )
            # Detect hallucinated Worker output
            if (
                state.verifier_output is not None
                and state.verifier_output.verdict == "FAIL"
                and state.verifier_output.reason is not None
                and state.verifier_output.reason.startswith(
                    "AGENT_HALLUCINATION:"
                )
            ):

                self._audit(
                    state,
                    actor="Verifier",
                    action="Hallucinated Worker output detected",
                )

                # Only create the exception after all retries are exhausted
                if state.retry_count >= state.max_retries:

                    state.exception = ExceptionRecord(
                        record_id=(
                            state.mortgage_application.application_id
                            if state.mortgage_application
                            else state.record_id
                        ),
                        reason_code="AGENT_HALLUCINATION",
                        severity=ValidationSeverity.BLOCKER,
                        message=state.verifier_output.reason,
                    )

            verdict = None

            if state.verifier_output is not None:
                verdict = state.verifier_output.verdict

            # Trace Success
            self._trace(
                state,
                agent="Verifier",
                status="SUCCESS",
                verdict=verdict,
                model="llama-3.3-70b-versatile",
            )

            # Audit Success
            self._audit(
                state,
                actor="Verifier",
                action=f"Verification completed with verdict: {verdict}",
            )

            return state

        except Exception as ex:

            print(f"Verifier failed: {ex}")

            # Trace Failure
            self._trace(
                state,
                agent="Verifier",
                status="FAILED",
                model="llama-3.3-70b-versatile",
            )

            # Audit Failure
            self._audit(
                state,
                actor="Verifier",
                action=f"Runtime exception: {str(ex)}",
            )

            raise


    def retry_node(
        self,
        state: WorkflowState,
    ) -> WorkflowState:

        print("\n========== Retry Agent ==========")

        state = self.retry_agent.execute(state)

        self._audit(
            state,
            actor="Retry Agent",
            action=(
                f"Retry {state.retry_count}/"
                f"{state.max_retries}"
            ),
        )

        self._trace(
            state,
            agent="Retry",
            status="SUCCESS",
        )

        return state

    # ---------------------------------------------------------
    # Approval Agent
    # ---------------------------------------------------------

    def approval_node(
        self,
        state: WorkflowState,
    ):

        print("\n========== Approval Agent ==========")

        state.current_agent = "Approval"

        try:

            # Audit Start
            self._audit(
                state,
                actor="Approval",
                action="Approval process started",
            )

            # Trace Start
            self._trace(
                state,
                agent="Approval",
                status="STARTED",
            )

            print("Mortgage application approved.")

            self.audit_service.record_approval(
                record_id=state.record_id,
                state="APPROVED",
                actor="Verifier",
                reason="Application approved after independent AI verification.",
            )

            self.application_service.update_status(
                record_id=state.record_id,
                status="APPROVED",
            )

            # Trace Success
            self._trace(
                state,
                agent="Approval",
                status="SUCCESS",
            )

            # Audit Success
            self._audit(
                state,
                actor="Approval",
                action="Mortgage application approved",
            )

            return state

        except Exception as ex:

            print(f"Approval failed: {ex}")

            # Trace Failure
            self._trace(
                state,
                agent="Approval",
                status="FAILED",
            )

            # Audit Failure
            self._audit(
                state,
                actor="Approval",
                action=f"Runtime exception: {str(ex)}",
            )

            raise

    # ---------------------------------------------------------
    # Exception Node
    # ---------------------------------------------------------

    def exception_node(
        self,
        state: WorkflowState,
    ):

        print("\n========== Exception Queue ==========")

        state.current_agent = "Exception"

        # Audit Start
        self._audit(
            state,
            actor="Exception",
            action="Exception workflow started",
        )

        # Trace Start
        self._trace(
            state,
            agent="Exception",
            status="STARTED",
        )

        try:

            # Persist business exception
            if state.exception is not None:

                self._persist_exception(state)


                self.application_service.update_status(
                    record_id=state.record_id,
                    status="NEEDS_HUMAN",
                )

                print(f"Reason Code : {state.exception.reason_code}")
                print(f"Message     : {state.exception.message}")

                self._audit(
                    state,
                    actor="Exception",
                    action=f"Exception persisted: {state.exception.reason_code}",
                )

            # Verifier rejected the application
            elif (
                state.verifier_output is not None
                and state.verifier_output.verdict != "PASS"
            ):


                self.application_service.update_status(
                    record_id=state.record_id,
                    status="NEEDS_HUMAN",
                )

                print(
                    f"Verifier Verdict : {state.verifier_output.verdict}"
                )
                print(
                    f"Reason           : {state.verifier_output.reason}"
                )

                self._audit(
                    state,
                    actor="Verifier",
                    action=(
                        f"Application rejected by verifier "
                        f"({state.verifier_output.verdict})"
                    ),
                )

            else:

                self._audit(
                    state,
                    actor="Exception",
                    action="Workflow entered exception node",
                )

            # Trace Success
            self._trace(
                state,
                agent="Exception",
                status="SUCCESS",
            )

            return state

        except Exception as ex:

            print(f"Exception node failed: {ex}")

            try:

                self._trace(
                    state,
                    agent="Exception",
                    status="FAILED",
                )

                self._audit(
                    state,
                    actor="Exception",
                    action=f"Exception node failed: {str(ex)}",
                )

            except Exception:
                # Never allow logging failures to crash the workflow
                pass

            return state
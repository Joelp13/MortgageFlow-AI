from app.state.graph_state import WorkflowState


class RetryAgent:

    def execute(
        self,
        state: WorkflowState,
    ) -> WorkflowState:

        state.current_agent = "Retry"

        state.retry_count += 1

        # Always use strongest model after first failure
        state.worker_model = "llama-3.3-70b-versatile"

        print(
            f"\n========== Retry Agent =========="
        )

        print(
            f"Retry {state.retry_count}/{state.max_retries}"
        )

        return state
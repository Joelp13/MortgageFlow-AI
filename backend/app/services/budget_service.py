from app.state.graph_state import WorkflowState


class BudgetService:
    """
    Enforces workflow-wide AI budget limits.
    """

    def check_budget(
        self,
        state: WorkflowState,
    ) -> tuple[bool, str | None]:

        #
        # Cost budget
        #

        if (
            state.workflow_cost_usd
            > state.max_workflow_cost_usd
        ):

            return (
                False,
                (
                    "Workflow exceeded maximum "
                    f"cost budget "
                    f"(${state.max_workflow_cost_usd:.6f})."
                ),
            )

        #
        # Token budget
        #

        if (
            state.workflow_tokens
            > state.max_workflow_tokens
        ):

            return (
                False,
                (
                    "Workflow exceeded maximum "
                    f"token budget "
                    f"({state.max_workflow_tokens})."
                ),
            )

        return (
            True,
            None,
        )
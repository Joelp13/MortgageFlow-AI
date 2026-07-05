import Card from "./ui/Card";
import { Wallet } from "lucide-react";

function WorkflowBudgetCard({ application }) {

    if (
        application.exception?.reason_code !==
        "BUDGET_EXCEEDED"
    ) {
        return null;
    }

    const remaining =
        application.max_workflow_cost_usd -
        application.workflow_cost_usd;

    return (

        <div
            style={{
                marginBottom: "48px",
            }}
        >

            <Card>

                <div
                    style={{
                        display: "flex",
                        alignItems: "center",
                        gap: "16px",
                        marginBottom: "24px",
                    }}
                >

                    <Wallet
                        size={34}
                        color="#DC2626"
                    />

                    <div>

                        <h2
                            style={{
                                margin: 0,
                            }}
                        >
                            Workflow Budget
                        </h2>

                        <p
                            style={{
                                margin: "6px 0 0",
                                color: "var(--muted)",
                            }}
                        >
                            AI execution exceeded the configured workflow budget.
                        </p>

                    </div>

                </div>

                <div
                    style={{
                        display: "grid",
                        gridTemplateColumns: "repeat(2, 1fr)",
                        gap: "18px",
                    }}
                >

                    <Metric
                        label="Workflow Cost"
                        value={`$${application.workflow_cost_usd.toFixed(6)}`}
                    />

                    <Metric
                        label="Budget Limit"
                        value={`$${application.max_workflow_cost_usd.toFixed(6)}`}
                    />

                    <Metric
                        label="Remaining Budget"
                        value={`$${remaining.toFixed(6)}`}
                    />

                    <Metric
                        label="Workflow Tokens"
                        value={application.workflow_tokens}
                    />

                    <Metric
                        label="Token Budget"
                        value={application.max_workflow_tokens}
                    />

                    <Metric
                        label="Reason"
                        value={application.exception.reason_code}
                    />

                </div>

            </Card>

        </div>

    );

}

function Metric({
    label,
    value,
}) {

    return (

        <div>

            <div
                style={{
                    fontSize: "12px",
                    color: "var(--muted)",
                    textTransform: "uppercase",
                    marginBottom: "6px",
                }}
            >
                {label}
            </div>

            <div
                style={{
                    fontWeight: 700,
                    fontSize: "20px",
                }}
            >
                {value}
            </div>

        </div>

    );

}

export default WorkflowBudgetCard;
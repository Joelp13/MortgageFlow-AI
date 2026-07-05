import Card from "./ui/Card";

import {
    CircleCheck,
    TriangleAlert,
    Clock3,
    Activity,
} from "lucide-react";

function WorkflowHealth({ stats }) {

    const approvalRate =
        stats.totalApplications === 0
            ? 0
            : Math.round(
                (stats.approvedApplications /
                    stats.totalApplications) * 100
            );

    let health = "Healthy";
    let healthColor = "var(--success)";

    if (approvalRate < 70) {
        health = "Attention";
        healthColor = "var(--warning)";
    }

    if (approvalRate < 50) {
        health = "Critical";
        healthColor = "var(--danger)";
    }

    return (

        <Card>

            <div
                style={{
                    display: "flex",
                    justifyContent: "space-between",
                    alignItems: "center",
                    marginBottom: "28px",
                }}
            >

                <div>

                    <h2
                        className="section-title"
                        style={{
                            marginBottom: "6px",
                        }}
                    >
                        Workflow Health
                    </h2>

                    <div
                        style={{
                            color: "var(--muted)",
                            fontSize: "14px",
                        }}
                    >
                        Overall AI pipeline status
                    </div>

                </div>

                <Activity
                    size={32}
                    color="var(--primary)"
                />

            </div>

            <div
                style={{
                    display: "flex",
                    alignItems: "baseline",
                    gap: "14px",
                    marginBottom: "30px",
                }}
            >

                <div
                    style={{
                        fontSize: "56px",
                        fontWeight: 700,
                        color: "var(--heading)",
                        lineHeight: 1,
                    }}
                >
                    {approvalRate}%
                </div>

                <div
                    style={{
                        color: "var(--muted)",
                    }}
                >
                    Approval Rate
                </div>

            </div>

            <div
                style={{
                    display: "flex",
                    flexDirection: "column",
                    gap: "18px",
                }}
            >

                <HealthRow
                    icon={
                        <CircleCheck
                            size={20}
                            color="var(--success)"
                        />
                    }
                    label="Approved"
                    value={stats.approvedApplications}
                />

                <HealthRow
                    icon={
                        <TriangleAlert
                            size={20}
                            color="var(--danger)"
                        />
                    }
                    label="Needs Review"
                    value={stats.totalExceptions}
                />

                <HealthRow
                    icon={
                        <Clock3
                            size={20}
                            color="var(--warning)"
                        />
                    }
                    label="Pending"
                    value={stats.pendingReview}
                />

            </div>

            <div
                style={{
                    marginTop: "30px",
                    paddingTop: "20px",
                    borderTop: "1px solid var(--border)",
                    display: "flex",
                    justifyContent: "space-between",
                    alignItems: "center",
                }}
            >

                <span
                    style={{
                        color: "var(--muted)",
                        fontWeight: 600,
                    }}
                >
                    Overall Status
                </span>

                <span
                    style={{
                        color: healthColor,
                        fontWeight: 700,
                        padding: "6px 14px",
                        borderRadius: "999px",
                        background:
                            health === "Healthy"
                                ? "#E8F8EE"
                                : health === "Attention"
                                ? "#FFF5E5"
                                : "#FDECEC",
                    }}
                >
                    {health}
                </span>

            </div>

        </Card>

    );

}

function HealthRow({

    icon,
    label,
    value,

}) {

    return (

        <div
            style={{
                display: "flex",
                alignItems: "center",
                justifyContent: "space-between",
            }}
        >

            <div
                style={{
                    display: "flex",
                    alignItems: "center",
                    gap: "12px",
                }}
            >

                {icon}

                <span
                    style={{
                        color: "var(--text)",
                    }}
                >
                    {label}
                </span>

            </div>

            <strong
                style={{
                    fontSize: "18px",
                    color: "var(--heading)",
                }}
            >
                {value}
            </strong>

        </div>

    );

}

export default WorkflowHealth;
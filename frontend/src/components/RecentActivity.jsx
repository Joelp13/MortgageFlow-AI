import Card from "./ui/Card";
import Badge from "./ui/Badge";
import EmptyState from "./ui/EmptyState";

import { useNavigate } from "react-router-dom";

import {
    FileText,
} from "lucide-react";

function RecentActivity({ applications }) {

    const navigate = useNavigate();

    if (!applications.length) {

        return (

            <Card>

                <h2 className="section-title">
                    Recent Activity
                </h2>

                <EmptyState
                    message="No recent applications."
                />

            </Card>

        );

    }

    function getBadgeType(status) {

        switch (status) {

            case "APPROVED":
                return "success";

            case "NEEDS_HUMAN":
                return "warning";

            default:
                return "primary";

        }

    }

    function getStatusLabel(status) {

        switch (status) {

            case "NEEDS_HUMAN":
                return "Needs Review";

            case "APPROVED":
                return "Approved";

            case "INGESTED":
                return "In Progress";

            case "RECEIVED":
                return "Received";

            case "FAILED":
                return "Failed";

            case "PENDING":
                return "Pending";

            default:
                return status
                    ?.replaceAll("_", " ")
                    .toLowerCase()
                    .replace(/\b\w/g, c => c.toUpperCase());

        }

    }

    return (

        <Card>

            <div
                style={{
                    marginBottom: "28px",
                }}
            >

                <h2 className="section-title">

                    Recent Activity

                </h2>

                <div
                    style={{
                        color: "var(--muted)",
                        fontSize: "14px",
                        marginTop: "6px",
                    }}
                >

                    Latest mortgage workflow updates

                </div>

            </div>

            {

                applications.map((application, index) => (

                    <div

                        key={application.id}

                        onClick={() =>
                            navigate(
                                `/applications/${application.record_id}`
                            )
                        }

                        style={{

                            display: "grid",

                            gridTemplateColumns:
                                "56px 1fr 120px 150px",

                            alignItems: "center",

                            columnGap: "20px",

                            padding: "18px 0",

                            cursor: "pointer",

                            borderBottom:
                                index !== applications.length - 1
                                    ? "1px solid var(--border)"
                                    : "none",

                            transition: "all .2s ease",

                        }}

                    >

                        <div
                            style={{
                                width: "50px",
                                height: "50px",
                                borderRadius: "14px",
                                background: "#FFF2EC",
                                display: "flex",
                                justifyContent: "center",
                                alignItems: "center",
                            }}
                        >

                            <FileText
                                size={24}
                                color="var(--primary)"
                            />

                        </div>

                        <div>

                            <div
                                style={{
                                    fontWeight: 700,
                                    color: "var(--heading)",
                                    fontSize: "17px",
                                    marginBottom: "4px",
                                }}
                            >

                                {application.record_id}

                            </div>

                            <div
                                style={{
                                    color: "var(--muted)",
                                    fontSize: "14px",
                                }}
                            >

                                {application.owner}

                            </div>

                        </div>

                        <div
                            style={{
                                fontWeight: 700,
                                color: "var(--heading)",
                                fontSize: "18px",
                                textAlign: "right",
                            }}
                        >

                            ₹{Number(application.amount).toLocaleString()}

                        </div>

                        <div
                            style={{
                                display: "flex",
                                justifyContent: "flex-end",
                            }}
                        >

                            <Badge
                                text={getStatusLabel(application.status)}
                                type={getBadgeType(application.status)}
                            />

                        </div>

                    </div>

                ))

            }

        </Card>

    );

}

export default RecentActivity;
import { useNavigate } from "react-router-dom";
import { FileText } from "lucide-react";

import StatusBadge from "./StatusBadge";

function ApplicationTable({

    applications,

}) {

    const navigate = useNavigate();

    function getCategoryLabel(category) {

        switch (category) {

            case "INTAKE":
                return "Intake";

            case "RENEWAL":
                return "Renewal";

            case "REVIEW":
                return "Review";

            default:
                return category;

        }

    }

    return (

        <div
            style={{
                overflowX: "auto",
            }}
        >

            <table
                className="application-table"
                style={{
                    width: "100%",
                    borderCollapse: "separate",
                    borderSpacing: "0",
                }}
            >

                <thead>

                    <tr>

                        <th>Application</th>

                        <th>Category</th>

                        <th style={{ textAlign: "right" }}>
                            Amount
                        </th>

                        <th>Status</th>


                    </tr>

                </thead>

                <tbody>

                    {

                        applications.map((application) => (

                            <tr

                                key={application.id}

                                onClick={() =>
                                    navigate(
                                        `/applications/${application.record_id}`
                                    )
                                }

                                style={{
                                    cursor: "pointer",
                                    transition: "all .2s ease",
                                }}

                            >

                                <td>

                                    <div
                                        style={{
                                            display: "flex",
                                            alignItems: "center",
                                            gap: "16px",
                                        }}
                                    >

                                        <div
                                            style={{
                                                width: "42px",
                                                height: "42px",
                                                borderRadius: "12px",
                                                background: "#FFF2EC",
                                                display: "flex",
                                                justifyContent: "center",
                                                alignItems: "center",
                                                flexShrink: 0,
                                            }}
                                        >

                                            <FileText
                                                size={18}
                                                color="var(--primary)"
                                            />

                                        </div>

                                        <div>

                                            <div
                                                style={{
                                                    fontWeight: 700,
                                                    color: "var(--heading)",
                                                }}
                                            >

                                                {application.record_id}

                                            </div>

                                            <div
                                                style={{
                                                    fontSize: "14px",
                                                    color: "var(--muted)",
                                                    marginTop: "4px",
                                                }}
                                            >

                                                {application.owner}

                                            </div>

                                        </div>

                                    </div>

                                </td>

                                <td>

                                    {getCategoryLabel(application.category)}

                                </td>

                                <td
                                    style={{
                                        textAlign: "right",
                                        fontWeight: 700,
                                        color: "var(--heading)",
                                    }}
                                >

                                    ₹{Number(
                                        application.amount ?? 0
                                    ).toLocaleString()}

                                </td>

                                <td>

                                    <StatusBadge
                                        status={application.status}
                                    />

                                </td>

                                

                            </tr>

                        ))

                    }

                </tbody>

            </table>

        </div>

    );

}

export default ApplicationTable;
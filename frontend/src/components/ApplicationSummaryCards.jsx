import Card from "./ui/Card";

import {
    BadgeCheck,
    IndianRupee,
    User,
    CalendarDays,
    Layers3,
    FolderTree,
} from "lucide-react";

function ApplicationSummaryCards({ application }) {

    function getStatusLabel(status) {

        switch (status) {

            case "APPROVED":
                return "Approved";

            case "NEEDS_HUMAN":
                return "Needs Review";

            case "INGESTED":
                return "In Progress";

            case "RECEIVED":
                return "Received";

            default:
                return status
                    ?.replaceAll("_", " ")
                    .toLowerCase()
                    .replace(/\b\w/g, c => c.toUpperCase());

        }

    }

    const cards = [

        {
            title: "Status",
            value: getStatusLabel(application.status),
            icon: <BadgeCheck size={26} />,
            color: "#16A34A",
            background: "#EEF9F2",
        },

        {
            title: "Amount",
            value: `₹${Number(application.amount).toLocaleString()}`,
            icon: <IndianRupee size={26} />,
            color: "#FF6B45",
            background: "#FFF5EF",
        },

        {
            title: "Version",
            value: `V${application.version}`,
            icon: <Layers3 size={26} />,
            color: "#7C3AED",
            background: "#F4EEFF",
        },

        {
            title: "Owner",
            value: application.owner,
            icon: <User size={26} />,
            color: "#2563EB",
            background: "#EEF4FF",
        },

        {
            title: "Category",
            value:
                application.category
                    ?.charAt(0)
                    .toUpperCase() +
                application.category
                    ?.slice(1)
                    .toLowerCase(),
            icon: <FolderTree size={26} />,
            color: "#F59E0B",
            background: "#FFF7EA",
        },

        {
            title: "Deadline",
            value: application.deadline,
            icon: <CalendarDays size={26} />,
            color: "#DC2626",
            background: "#FDEEEF",
        },

    ];

    return (

        <div
            style={{
                display: "flex",
                justifyContent: "center",
                marginBottom: "48px",
            }}
        >

            <div
                style={{
                    display: "grid",
                    gridTemplateColumns: "repeat(3, 320px)",
                    gap: "24px",
                }}
            >

                {

                    cards.map((card) => (

                        <Card key={card.title}>

                            <div
                                style={{
                                    width: "60px",
                                    height: "60px",
                                    borderRadius: "18px",
                                    background: card.background,
                                    display: "flex",
                                    justifyContent: "center",
                                    alignItems: "center",
                                    color: card.color,
                                    marginBottom: "28px",
                                }}
                            >

                                {card.icon}

                            </div>

                            <div
                                style={{
                                    color: "var(--muted)",
                                    fontSize: "13px",
                                    textTransform: "uppercase",
                                    letterSpacing: "1px",
                                    fontWeight: 600,
                                    marginBottom: "14px",
                                }}
                            >

                                {card.title}

                            </div>

                            <div
                                style={{
                                    color: "var(--heading)",
                                    fontSize: "30px",
                                    fontWeight: 700,
                                    lineHeight: 1.2,
                                }}
                            >

                                {card.value}

                            </div>

                        </Card>

                    ))

                }

            </div>

        </div>

    );

}

export default ApplicationSummaryCards;
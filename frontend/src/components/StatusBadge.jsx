function StatusBadge({ status }) {

    const styles = {

        APPROVED: {
            background: "#DCFCE7",
            color: "#15803D",
        },

        NEEDS_HUMAN: {
            background: "#FEF3C7",
            color: "#B45309",
        },

        INGESTED: {
            background: "#DBEAFE",
            color: "#1D4ED8",
        },

        RECEIVED: {
            background: "#EDE9FE",
            color: "#6D28D9",
        },

        FAILED: {
            background: "#FEE2E2",
            color: "#B91C1C",
        },

    };

    const badge = styles[status] || {

        background: "#F3F4F6",

        color: "#374151",

    };

    return (

        <span

            style={{

    display: "inline-flex",

    alignItems: "center",

    justifyContent: "center",

    minWidth: "120px",

    padding: "8px 14px",

    borderRadius: "999px",

    fontSize: "12px",

    fontWeight: "700",

    letterSpacing: ".03em",

    background: badge.background,

    color: badge.color,

}}

        >

            {status}

        </span>

    );

}

export default StatusBadge;
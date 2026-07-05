import Card from "./ui/Card";

function StatCard({

    title,
    value,
    subtitle,
    icon,
    color,

}) {

    return (

        <Card>

            <div
    style={{

        display: "flex",

        alignItems: "center",

        gap: "14px",

        marginBottom: "6px",

    }}
>

    <div
        style={{

            width: "54px",

            height: "54px",

            borderRadius: "14px",

            background: `${color}15`,

            display: "flex",

            justifyContent: "center",

            alignItems: "center",

            color,

            flexShrink: 0,

        }}
    >

        {icon}

    </div>

    <div
        style={{

            fontSize: "22px",

            fontWeight: 600,

            color: "var(--heading)",

        }}
    >

        {title}

    </div>

</div>

            <div
                style={{
                    fontSize: "52px",
                    fontWeight: 700,
                    color: "var(--heading)",
                    lineHeight: 1,
                    marginBottom: "14px",
                }}
            >

                {value}

            </div>

            <div
                style={{
                    color: "var(--muted)",
                    fontSize: "15px",
                    marginBottom: "24px",
                }}
            >

                {subtitle}

            </div>

            <div
    style={{
        marginTop: "8px",
        width: "48px",
        height: "4px",
        borderRadius: "999px",
        background: color,
    }}
/>

        </Card>

    );

}

export default StatCard;
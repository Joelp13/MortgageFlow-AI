function PageHeader({

    eyebrow,

    title,

    subtitle,

}) {

    return (

        <div
            style={{
                marginBottom: "48px",
            }}
        >

            <div
                style={{
                    display: "inline-flex",
                    alignItems: "center",
                    gap: "8px",
                    marginBottom: "18px",
                    padding: "8px 16px",
                    borderRadius: "999px",
                    background: "#FFF3EC",
                    color: "var(--primary)",
                    fontSize: "12px",
                    fontWeight: 700,
                    letterSpacing: "1.6px",
                    textTransform: "uppercase",
                }}
            >

                {eyebrow}

            </div>

            <h1
                style={{
                    fontSize: "56px",
                    fontWeight: 700,
                    lineHeight: 1.05,
                    color: "var(--heading)",
                    marginBottom: "18px",
                }}
            >

                {title}

            </h1>

            <p
                style={{
                    maxWidth: "720px",
                    fontSize: "20px",
                    lineHeight: 1.8,
                    color: "var(--muted)",
                    marginBottom: "28px",
                }}
            >

                {subtitle}

            </p>

            <div
                style={{
                    width: "120px",
                    height: "4px",
                    borderRadius: "999px",
                    background:
                        "linear-gradient(90deg,#FF6B45,#F7B267)",
                }}
            />

        </div>

    );

}

export default PageHeader;
import { Circle } from "lucide-react";

function Navbar() {

    return (

        <header
            style={{
                height: "84px",
                background: "var(--surface)",
                borderBottom: "1px solid var(--border)",
                display: "flex",
                justifyContent: "space-between",
                alignItems: "center",
                padding: "0 32px",
                position: "sticky",
                top: 0,
                zIndex: 1000,
            }}
        >

            <div>

                <div
                    style={{
                        fontSize: "18px",
                        fontWeight: 700,
                        color: "var(--heading)",
                        letterSpacing: "-0.4px",
                    }}
                >
                    CEDX Mortgage AI Platform
                </div>

            </div>

            <div
                style={{
                    display: "flex",
                    alignItems: "center",
                    gap: "12px",
                }}
            >

                <Circle
                    size={10}
                    fill="#16A34A"
                    color="#16A34A"
                />

                <span
                    style={{
                        fontWeight: 600,
                        color: "var(--heading)",
                    }}
                >
                    Joel Martin
                </span>

            </div>

        </header>

    );

}

export default Navbar;
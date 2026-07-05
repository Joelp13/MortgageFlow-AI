import { NavLink } from "react-router-dom";

import {
    LayoutDashboard,
    FileText,
    Upload,
    TriangleAlert,
    History,
    Circle,
} from "lucide-react";

const menuItems = [
    {
        name: "Dashboard",
        path: "/",
        icon: LayoutDashboard,
    },
    {
        name: "Applications",
        path: "/applications",
        icon: FileText,
    },
    {
        name: "Upload",
        path: "/upload",
        icon: Upload,
    },
    {
        name: "Exception Queue",
        path: "/exceptions",
        icon: TriangleAlert,
    },
    {
        name: "Approval History",
        path: "/approval-history",
        icon: History,
    },
];

function Sidebar() {

    return (

        <aside
            style={{
                width: "260px",
                background: "var(--surface)",
                borderRight: "1px solid var(--border)",
                padding: "28px 16px",
                display: "flex",
                flexDirection: "column",
                justifyContent: "space-between",
                position: "sticky",
                top: "84px",
                height: "calc(100vh - 84px)",
            }}
        >

            <div>

                <div
                    style={{
                        fontSize: "12px",
                        fontWeight: 700,
                        letterSpacing: "1.4px",
                        color: "var(--muted)",
                        textTransform: "uppercase",
                        marginBottom: "18px",
                        paddingLeft: "14px",
                    }}
                >
                    Workspace
                </div>

                {

                    menuItems.map((item) => {

                        const Icon = item.icon;

                        return (

                            <NavLink
                                key={item.path}
                                to={item.path}
                                style={({ isActive }) => ({

                                    display: "flex",

                                    alignItems: "center",

                                    gap: "14px",

                                    padding: "14px 18px",

                                    marginBottom: "8px",

                                    borderRadius: "14px",

                                    textDecoration: "none",

                                    transition: "all .2s ease",

                                    background: isActive
                                        ? "#FFF1EA"
                                        : "transparent",

                                    color: isActive
                                        ? "var(--primary)"
                                        : "var(--heading)",

                                    fontWeight: isActive
                                        ? 600
                                        : 500,

                                })}
                            >

                                <Icon size={20} />

                                {item.name}

                            </NavLink>

                        );

                    })

                }

            </div>

            <div
                style={{
                    borderTop: "1px solid var(--border)",
                    paddingTop: "20px",
                }}
            >

                <div
                    style={{
                        fontSize: "12px",
                        textTransform: "uppercase",
                        letterSpacing: "1.2px",
                        color: "var(--muted)",
                        marginBottom: "14px",
                    }}
                >
                    AI Workflow
                </div>

                <div
                    style={{
                        display: "flex",
                        alignItems: "center",
                        gap: "10px",
                        fontSize: "14px",
                        color: "var(--heading)",
                    }}
                >

                    <Circle
                        size={10}
                        fill="#16A34A"
                        color="#16A34A"
                    />

                    System Healthy

                </div>

            </div>

        </aside>

    );

}

export default Sidebar;
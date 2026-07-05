import Card from "./ui/Card";

import {
    History,
    CircleCheck,
    Play,
    ShieldCheck,
    FileCheck,
} from "lucide-react";

function AuditTimeline({ events }) {

    const latestEvents = Object.values(

        events.reduce((result, event) => {

            const existing = result[event.sequence];

            if (

                !existing ||

                new Date(event.timestamp) >

                new Date(existing.timestamp)

            ) {

                result[event.sequence] = event;

            }

            return result;

        }, {})

    ).sort(

        (a, b) => a.sequence - b.sequence

    );

    function getIcon(action) {

        const value = action.toLowerCase();

        if (value.includes("started")) {

            return <Play size={18} />;

        }

        if (value.includes("verification")) {

            return <ShieldCheck size={18} />;

        }

        if (

            value.includes("approved") ||

            value.includes("completed")

        ) {

            return <CircleCheck size={18} />;

        }

        return <FileCheck size={18} />;

    }

    function getColor(action) {

        const value = action.toLowerCase();

        if (value.includes("approved")) {

            return "#16A34A";

        }

        if (value.includes("verification")) {

            return "#2563EB";

        }

        if (value.includes("started")) {

            return "#F59E0B";

        }

        return "var(--primary)";

    }

    return (

        <Card>

            <div
                style={{
                    display: "flex",
                    alignItems: "center",
                    gap: "12px",
                    marginBottom: "30px",
                }}
            >

                <History
                    size={26}
                    color="var(--primary)"
                />

                <div>

                    <h2
                        className="section-title"
                        style={{
                            margin: 0,
                        }}
                    >
                        Audit Timeline
                    </h2>

                    <div
                        style={{
                            color: "var(--muted)",
                            fontSize: "14px",
                            marginTop: "4px",
                        }}
                    >
                        Complete workflow history
                    </div>

                </div>

            </div>

            {

                latestEvents.length === 0 ?

                    (

                        <p>No audit events found.</p>

                    )

                    :

                    latestEvents.map((event, index) => {

                        const color = getColor(event.action);

                        return (

                            <div

                                key={event.id}

                                style={{

                                    display: "flex",

                                    gap: "18px",

                                    paddingBottom: "22px",

                                    marginBottom:

                                        index !== latestEvents.length - 1

                                            ? "22px"

                                            : 0,

                                    borderBottom:

                                        index !== latestEvents.length - 1

                                            ? "1px solid var(--border)"

                                            : "none",

                                }}

                            >

                                <div
                                    style={{
                                        width: "48px",
                                        height: "48px",
                                        borderRadius: "14px",
                                        background: `${color}15`,
                                        color,
                                        display: "flex",
                                        justifyContent: "center",
                                        alignItems: "center",
                                        flexShrink: 0,
                                    }}
                                >

                                    {getIcon(event.action)}

                                </div>

                                <div
                                    style={{
                                        flex: 1,
                                    }}
                                >

                                    <div
                                        style={{
                                            display: "flex",
                                            justifyContent: "space-between",
                                            alignItems: "flex-start",
                                            gap: "20px",
                                        }}
                                    >

                                        <div>

                                            <div
                                                style={{
                                                    fontWeight: 700,
                                                    color: "var(--heading)",
                                                    marginBottom: "6px",
                                                }}
                                            >

                                                {event.action}

                                            </div>

                                            <div
                                                style={{
                                                    color: "var(--muted)",
                                                    fontSize: "14px",
                                                }}
                                            >

                                                {event.actor}

                                            </div>

                                        </div>

                                        <div
                                            style={{
                                                color: "var(--muted)",
                                                fontSize: "13px",
                                                whiteSpace: "nowrap",
                                            }}
                                        >

                                            {

                                                new Date(

                                                    event.timestamp

                                                ).toLocaleString()

                                            }

                                        </div>

                                    </div>

                                </div>

                            </div>

                        );

                    })

            }

        </Card>

    );

}

export default AuditTimeline;
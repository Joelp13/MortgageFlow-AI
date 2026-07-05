import Card from "./ui/Card";

import {
    Cpu,
    Bot,
    CheckCircle2,
    AlertTriangle,
    Clock3,
} from "lucide-react";

function TraceTimeline({ traces }) {

    const latestTraces = Object.values(

        traces.reduce((result, trace) => {

            const existing = result[trace.agent];

            if (

                !existing ||

                new Date(trace.timestamp) >

                new Date(existing.timestamp)

            ) {

                result[trace.agent] = trace;

            }

            return result;

        }, {})

    );

    function getStatusLabel(status) {

        switch (status) {

            case "SUCCESS":
                return "Completed";

            case "FAILED":
                return "Failed";

            case "RUNNING":
            case "STARTED":
                return "Running";

            default:
                return status;

        }

    }

    function getStatusColor(status) {

        switch (status) {

            case "SUCCESS":
                return "#16A34A";

            case "FAILED":
                return "#DC2626";

            case "RUNNING":
            case "STARTED":
                return "#F59E0B";

            default:
                return "var(--primary)";

        }

    }

    function getStatusIcon(status) {

        switch (status) {

            case "SUCCESS":
                return <CheckCircle2 size={18} />;

            case "FAILED":
                return <AlertTriangle size={18} />;

            case "RUNNING":
            case "STARTED":
                return <Clock3 size={18} />;

            default:
                return <Cpu size={18} />;

        }

    }

    function formatTimestamp(timestamp) {

        const date = new Date(timestamp);

        return `${date.toLocaleDateString(undefined, {

            month: "short",

            day: "numeric",

            year: "numeric",

        })} • ${date.toLocaleTimeString(undefined, {

            hour: "numeric",

            minute: "2-digit",

        })}`;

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

                <Cpu
                    size={26}
                    color="var(--primary)"
                />

                <div>

                    <h2
                        className="section-title"
                        style={{ margin: 0 }}
                    >
                        Agent Trace Timeline
                    </h2>

                    <div
                        style={{
                            color: "var(--muted)",
                            fontSize: "14px",
                            marginTop: "4px",
                        }}
                    >
                        AI workflow execution across all agents
                    </div>

                </div>

            </div>

            {

                latestTraces.length === 0 ?

                    (

                        <p>No traces found.</p>

                    )

                    :

                    latestTraces.map((trace, index) => {

                        const statusColor =
                            getStatusColor(trace.status);

                        const metadata = [];

// Model
if (trace.model) {

    metadata.push({
        label: "Model",
        value: trace.model,
    });

}

// Prompt Version
if (trace.prompt_version) {

    metadata.push({
        label: "Prompt",
        value: trace.prompt_version,
    });

}


// Verifier verdict
if (trace.verdict) {

    metadata.push({
        label: "Verdict",
        value: trace.verdict,
    });

}

// Latency
if (trace.latency_ms != null) {

    metadata.push({
        label: "Latency",
        value: `${Math.round(trace.latency_ms)} ms`,
    });

}

// Prompt tokens
if (trace.tokens_in != null) {

    metadata.push({
        label: "Input Tokens",
        value: trace.tokens_in.toLocaleString(),
    });

}

// Completion tokens
if (trace.tokens_out != null) {

    metadata.push({
        label: "Output Tokens",
        value: trace.tokens_out.toLocaleString(),
    });

}

// Cost
if (trace.cost_usd != null && trace.cost_usd > 0) {

    metadata.push({
        label: "Cost",
        value: `$${Number(trace.cost_usd).toFixed(6)}`,
    });

}

// Retries
metadata.push({
    label: "Retries",
    value: trace.retries ?? 0,
});

// Timestamp
metadata.push({
    label: "Executed",
    value: formatTimestamp(trace.timestamp),
});

                        return (

                            <div

                                key={trace.id}

                                style={{

                                    paddingBottom: "24px",

                                    marginBottom:

                                        index !== latestTraces.length - 1

                                            ? "24px"

                                            : 0,

                                    borderBottom:

                                        index !== latestTraces.length - 1

                                            ? "1px solid var(--border)"

                                            : "none",

                                }}

                            >

                                <div
                                    style={{
                                        display: "flex",
                                        justifyContent: "space-between",
                                        alignItems: "center",
                                        marginBottom: "18px",
                                    }}
                                >

                                    <div
                                        style={{
                                            display: "flex",
                                            gap: "14px",
                                            alignItems: "center",
                                        }}
                                    >

                                        <div
                                            style={{
                                                width: "50px",
                                                height: "50px",
                                                borderRadius: "14px",
                                                background: "#FFF3EC",
                                                display: "flex",
                                                justifyContent: "center",
                                                alignItems: "center",
                                                color: "var(--primary)",
                                            }}
                                        >

                                            <Bot size={22} />

                                        </div>

                                        <div>

                                            <div
                                                style={{
                                                    fontWeight: 700,
                                                    fontSize: "20px",
                                                    color: "var(--heading)",
                                                }}
                                            >

                                                {trace.agent}

                                            </div>

                                            <div
                                                style={{
                                                    color: "var(--muted)",
                                                    marginTop: "4px",
                                                }}
                                            >

                                                AI Agent

                                            </div>

                                        </div>

                                    </div>

                                    <div
                                        style={{
                                            display: "flex",
                                            alignItems: "center",
                                            gap: "8px",
                                            color: statusColor,
                                            fontWeight: 600,
                                        }}
                                    >

                                        {getStatusIcon(trace.status)}

                                        {getStatusLabel(trace.status)}

                                    </div>

                                </div>

                                <div
                                    style={{
                                        display: "flex",
                                        flexWrap: "wrap",
                                        gap: "28px",
                                    }}
                                >

                                    {

                                        metadata.map(item => (

                                            <div
                                                key={item.label}
                                                style={{
                                                    minWidth: "180px",
                                                }}
                                            >

                                                <div
                                                    style={{
                                                        color: "var(--muted)",
                                                        fontSize: "13px",
                                                        marginBottom: "6px",
                                                    }}
                                                >

                                                    {item.label}

                                                </div>

                                                <div
                                                    style={{
                                                        fontWeight: 600,
                                                        color: "var(--heading)",
                                                    }}
                                                >

                                                    {item.value}

                                                </div>

                                            </div>

                                        ))

                                    }

                                </div>

                            </div>

                        );

                    })

            }

        </Card>

    );

}

export default TraceTimeline;
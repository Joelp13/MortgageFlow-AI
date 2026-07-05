import { useEffect, useState } from "react";
import { useNavigate, useParams } from "react-router-dom";
import { ArrowLeft } from "lucide-react";

import AuditTimeline from "../components/AuditTimeline";
import TraceTimeline from "../components/TraceTimeline";
import ApplicationSummaryCards from "../components/ApplicationSummaryCards";
import WorkflowBudgetCard from "../components/WorkflowBudgetCard";

import {
    getApplication,
    getAudit,
    getTraces,
} from "../api/applicationDetailService";

function ApplicationDetails() {

    const { recordId } = useParams();

    const navigate = useNavigate();

    const [application, setApplication] = useState(null);
    const [auditEvents, setAuditEvents] = useState([]);
    const [traces, setTraces] = useState([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {

        loadApplication();

    }, []);

    async function loadApplication() {

        try {

            const applicationData =
                await getApplication(recordId);

            setApplication(applicationData);

            const auditData =
                await getAudit(recordId);

            setAuditEvents(auditData);

            const traceData =
                await getTraces(recordId);

            setTraces(traceData);

        }

        catch (error) {

            console.error(error);

        }

        finally {

            setLoading(false);

        }

    }

    if (loading) {

        return <h2>Loading application...</h2>;

    }

    if (!application) {

        return <h2>Application not found.</h2>;

    }

    return (

        <div>

            <div
                style={{
                    marginBottom: "48px",
                }}
            >

                <button
    onClick={() => navigate("/applications")}
    style={{
        display: "inline-flex",
        alignItems: "center",
        gap: "8px",
        border: "none",
        background: "transparent",
        color: "var(--primary)",
        cursor: "pointer",
        padding: 0,
        marginBottom: "32px",
        fontWeight: 600,
        fontSize: "15px",
    }}
>

    <ArrowLeft size={18} />

    Applications

</button>

<div
    style={{
        color: "var(--primary)",
        fontSize: "13px",
        fontWeight: 700,
        letterSpacing: "2px",
        textTransform: "uppercase",
        marginBottom: "14px",
    }}
>

    Application Details

</div>

<h1
    style={{
        fontSize: "56px",
        fontWeight: 700,
        lineHeight: 1.1,
        color: "var(--heading)",
        marginBottom: "18px",
    }}
>

    {application.record_id}

</h1>

<p
    style={{
        color: "var(--muted)",
        fontSize: "18px",
        lineHeight: 1.7,
        maxWidth: "720px",
        margin: 0,
    }}
>

    Review application details, audit events and AI agent execution history.

</p>

                <p
                    style={{
                        color: "var(--muted)",
                        fontSize: "18px",
                        lineHeight: 1.7,
                        maxWidth: "720px",
                        margin: 0,
                    }}
                >

                    Review application details, audit events and AI agent execution history.

                </p>

            </div>

            <ApplicationSummaryCards
                application={application}
            />
            <WorkflowBudgetCard
    application={application}
/>
            <AuditTimeline
                events={auditEvents}
            />

            <TraceTimeline
                traces={traces}
            />

        </div>

    );

}

export default ApplicationDetails;
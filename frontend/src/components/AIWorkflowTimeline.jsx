import Card from "./ui/Card";
import TimelineStep from "./TimelineStep";

function AIWorkflowTimeline({

    traces,

}) {

    if (!traces.length) {

        return null;

    }

    const latestStatus = {};

    traces.forEach(trace => {

        latestStatus[trace.agent] = trace.status;

    });

    const labels = {

        Intake: "Document Intake",

        Orchestrator: "AI Analysis",

        Verifier: "AI Verification",

        Approval: "Final Approval",

        Exception: "Exception Review",

    };

    return (

        <Card>

            <h2>

                AI Workflow Execution

            </h2>

            {

                Object.entries(labels).map(

                    ([agent, label]) => (

                        <TimelineStep

                            key={agent}

                            label={label}

                            status={

                                latestStatus[agent]

                            }

                        />

                    )

                )

            }

        </Card>

    );

}

export default AIWorkflowTimeline;
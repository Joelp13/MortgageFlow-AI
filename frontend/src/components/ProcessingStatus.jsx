import Card from "./ui/Card";

import {

    Circle,

    CheckCircle2,

    LoaderCircle,

} from "lucide-react";

function ProcessingStatus({

    processing,

}) {

    if (!processing) {

        return null;

    }

    const steps = [

        "Intake",

        "Normalization",

        "Validation",

        "Classification",

        "Verifier",

        "Approval",

    ];

    return (

        <Card>

            <h2
                style={{
                    marginBottom: "25px",
                }}
            >

                Processing Application

            </h2>

            {

                steps.map((step, index) => (

                    <TimelineStep

                        key={step}

                        title={step}

                        index={index}

                    />

                ))

            }

        </Card>

    );

}

function TimelineStep({

    title,

    index,

}) {

    const current = Math.min(

        Math.floor(Date.now() / 700) % 6,

        5

    );

    let icon;

    let color;

    if (index < current) {

        icon = <CheckCircle2 size={22} />;

        color = "#16A34A";

    }

    else if (index === current) {

        icon =

            <LoaderCircle

                size={22}

                className="spin"

            />;

        color = "#2563EB";

    }

    else {

        icon = <Circle size={22} />;

        color = "#94A3B8";

    }

    return (

        <div

            style={{

                display: "flex",

                alignItems: "center",

                gap: "18px",

                padding: "14px 0",

            }}

        >

            <div
                style={{
                    color,
                }}
            >

                {icon}

            </div>

            <div
                style={{
                    fontWeight: 600,
                }}
            >

                {title}

            </div>

        </div>

    );

}

export default ProcessingStatus;
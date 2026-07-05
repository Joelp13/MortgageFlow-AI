import {

    CheckCircle2,

    LoaderCircle,

    Circle,

    XCircle,

} from "lucide-react";

function TimelineStep({

    label,

    status,

}) {

    let icon;

    let color;

    switch (status) {

        case "SUCCESS":

            icon = <CheckCircle2 size={22} />;

            color = "#16A34A";

            break;

        case "STARTED":

            icon = <LoaderCircle size={22} className="spin" />;

            color = "#2563EB";

            break;

        case "FAILED":

            icon = <XCircle size={22} />;

            color = "#DC2626";

            break;

        default:

            icon = <Circle size={22} />;

            color = "#94A3B8";

    }

    return (

        <div
            className="timeline-step"
        >

            <div
                style={{ color }}
            >

                {icon}

            </div>

            <div>

                <strong>

                    {label}

                </strong>

            </div>

        </div>

    );

}

export default TimelineStep;
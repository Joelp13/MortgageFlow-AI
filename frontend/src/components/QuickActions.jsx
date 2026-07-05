import { useNavigate } from "react-router-dom";

import Card from "./ui/Card";

import {
    Upload,
    Files,
    TriangleAlert,
    History,
} from "lucide-react";

function QuickActions() {

    const navigate = useNavigate();

    const actions = [

        {
            title: "Upload Files",
            icon: <Upload size={22} />,
            route: "/upload",
        },

        {
            title: "Applications",
            icon: <Files size={22} />,
            route: "/applications",
        },

        {
            title: "Exceptions",
            icon: <TriangleAlert size={22} />,
            route: "/exceptions",
        },

        {
            title: "Approval History",
            icon: <History size={22} />,
            route: "/approval-history",
        },

    ];

    return (

        <Card>

            <h2 className="section-title">

                Quick Actions

            </h2>

            <div className="quick-actions-grid">

                {

                    actions.map(action => (

                        <button

                            key={action.title}

                            className="quick-action"

                            onClick={() => navigate(action.route)}

                        >

                            <div className="quick-action-icon">

                                {action.icon}

                            </div>

                            <span>

                                {action.title}

                            </span>

                        </button>

                    ))

                }

            </div>

        </Card>

    );

}

export default QuickActions;
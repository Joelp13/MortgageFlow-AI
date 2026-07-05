import StatCard from "./StatCard";

import {
    FileText,
    BadgeCheck,
    TriangleAlert,
    Clock3,
} from "lucide-react";

function DashboardStats({ stats }) {

    return (

        <div className="page-grid">

            <StatCard
                title="Applications"
                value={stats.totalApplications}
                subtitle="Total mortgage records"
                icon={
                    <FileText
                        size={34}
                        strokeWidth={2}
                    />
                }
                color="var(--primary)"
            />

            <StatCard
                title="Approved"
                value={stats.approvedApplications}
                subtitle="Successfully processed"
                icon={
                    <BadgeCheck
                        size={34}
                        strokeWidth={2}
                    />
                }
                color="var(--success)"
            />

            <StatCard
                title="Needs Review"
                value={stats.totalExceptions}
                subtitle="Awaiting human review"
                icon={
                    <TriangleAlert
                        size={34}
                        strokeWidth={2}
                    />
                }
                color="var(--danger)"
            />

            <StatCard
                title="Pending"
                value={stats.pendingReview}
                subtitle="Currently processing"
                icon={
                    <Clock3
                        size={34}
                        strokeWidth={2}
                    />
                }
                color="var(--warning)"
            />

        </div>

    );

}

export default DashboardStats;
import { useEffect, useState } from "react";

import PageHeader from "../components/ui/PageHeader";
import DashboardStats from "../components/DashboardStats";

import { getDashboardStatistics } from "../api/dashboardService";
import RecentActivity from "../components/RecentActivity";

import WorkflowHealth from "../components/WorkflowHealth";
import QuickActions from "../components/QuickActions";

function Dashboard() {

    const [stats, setStats] = useState({
        totalApplications: 0,
        approvedApplications: 0,
        pendingReview: 0,
        totalExceptions: 0,
    });

    const [loading, setLoading] = useState(true);

    useEffect(() => {

        loadDashboard();

    }, []);

    async function loadDashboard() {

        try {

            const dashboardStats =
                await getDashboardStatistics();

            setStats(dashboardStats);

        }

        catch (error) {

            console.error(
                "Failed to load dashboard statistics:",
                error
            );

        }

        finally {

            setLoading(false);

        }

    }

    if (loading) {

        return <h2>Loading Dashboard...</h2>;

    }

    return (

        <div className="page">

           <PageHeader
    eyebrow="Enterprise Mortgage Platform"
    title="Mortgage Dashboard"
    subtitle="Monitor AI underwriting, approval decisions, exception handling and workflow health across every mortgage application in real time."
/>

            <DashboardStats
                stats={stats}
            />

            <div
    className="page-grid-two"
>

    <WorkflowHealth
        stats={stats}
    />

    <RecentActivity
        applications={stats.recentApplications}
    />

</div>

    <QuickActions />

        </div>

    );

}

export default Dashboard;
import { getApplications } from "./applicationService";

export async function getDashboardStatistics() {

    const applications = await getApplications();

    // Keep only the latest version of each application
    const latestApplications = Object.values(

        applications.reduce((acc, application) => {

            if (

                !acc[application.record_id] ||

                (application.version ?? 0) >
                    (acc[application.record_id].version ?? 0)

            ) {

                acc[application.record_id] = application;

            }

            return acc;

        }, {})

    );

    const totalApplications = latestApplications.length;

    const approvedApplications = latestApplications.filter(

        application => application.status === "APPROVED"

    ).length;

    const pendingReview = latestApplications.filter(

        application =>

            application.status === "RECEIVED" ||

            application.status === "INGESTED"

    ).length;

    // Needs Human Review
    const totalExceptions = latestApplications.filter(

        application => application.status === "NEEDS_HUMAN"

    ).length;

    const recentApplications = [...latestApplications]

        .sort((a, b) => b.id - a.id)

        .slice(0, 5);

    return {

        totalApplications,

        approvedApplications,

        pendingReview,

        totalExceptions,

        recentApplications,

    };

}
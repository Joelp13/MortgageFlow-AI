import { useEffect, useMemo, useState } from "react";

import PageHeader from "../components/ui/PageHeader";
import Card from "../components/ui/Card";

import ApplicationToolbar from "../components/ApplicationToolbar";
import ApplicationTable from "../components/ApplicationTable";

import { getApplications } from "../api/applicationService";

function Applications() {

    const [applications, setApplications] = useState([]);

    const [loading, setLoading] = useState(true);

    const [search, setSearch] = useState("");

    const [status, setStatus] = useState("");

    const [category, setCategory] = useState("");

    useEffect(() => {

        loadApplications();

    }, []);

    async function loadApplications() {

        try {

            const data = await getApplications();

            setApplications(data);

        }

        catch (error) {

            console.error(error);

        }

        finally {

            setLoading(false);

        }

    }

    const filteredApplications = useMemo(() => {

        // Keep only the latest version of each record

        const latestApplications = [];

        const seen = new Set();

        [...applications]

            .sort((a, b) => {

                if (a.record_id === b.record_id) {

                    return (b.version ?? 0) - (a.version ?? 0);

                }

                return b.id - a.id;

            })

            .forEach(application => {

                if (!seen.has(application.record_id)) {

                    seen.add(application.record_id);

                    latestApplications.push(application);

                }

            });

        return latestApplications.filter(application => {

            const matchesSearch =

                application.record_id
                    ?.toLowerCase()
                    .includes(search.toLowerCase())

                ||

                application.owner
                    ?.toLowerCase()
                    .includes(search.toLowerCase())

                ||

                application.category
                    ?.toLowerCase()
                    .includes(search.toLowerCase());

            const matchesStatus =

                status === "" ||

                application.status === status;

            const matchesCategory =

                category === "" ||

                application.category === category;

            return (

                matchesSearch &&

                matchesStatus &&

                matchesCategory

            );

        });

    }, [

        applications,

        search,

        status,

        category,

    ]);

    if (loading) {

        return <h2>Loading Applications...</h2>;

    }

    return (

        <div className="page">

            <PageHeader
                eyebrow="Application Management"
                title="Mortgage Applications"
                subtitle="Browse, filter and review mortgage applications processed by the AI workflow."
            />

            <Card>

                

                <ApplicationToolbar

                    search={search}
                    setSearch={setSearch}

                    status={status}
                    setStatus={setStatus}

                    category={category}
                    setCategory={setCategory}

                    totalRecords={filteredApplications.length}

                />

                <ApplicationTable

                    applications={filteredApplications}

                />

            </Card>

        </div>

    );

}

export default Applications;
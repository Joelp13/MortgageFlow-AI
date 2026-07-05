import {
    useEffect,
    useMemo,
    useState,
} from "react";

import PageHeader from "../components/ui/PageHeader";
import Card from "../components/ui/Card";

import ApprovalHistoryToolbar from "../components/ApprovalHistoryToolbar";
import ApprovalTable from "../components/ApprovalTable";

import {
    getApprovalHistory,
} from "../api/approvalHistoryService";

function ApprovalHistory() {

    const [
        approvals,
        setApprovals,
    ] = useState([]);

    const [
        loading,
        setLoading,
    ] = useState(true);

    const [
        search,
        setSearch,
    ] = useState("");

    const [
        state,
        setState,
    ] = useState("");

    const [
        actor,
        setActor,
    ] = useState("");

    useEffect(() => {

        loadHistory();

    }, []);

    async function loadHistory() {

        try {

            const data =
                await getApprovalHistory();

            setApprovals(data);

        }

        catch (error) {

            console.error(error);

        }

        finally {

            setLoading(false);

        }

    }

    const filteredApprovals = useMemo(() => {

        return approvals.filter(approval => {

            const matchesSearch =

                approval.record_id
                    ?.toLowerCase()
                    .includes(search.toLowerCase());

            const matchesState =

                state === "" ||

                approval.state === state;

            const matchesActor =

                actor === "" ||

                approval.actor === actor;

            return (

                matchesSearch &&

                matchesState &&

                matchesActor

            );

        });

    }, [

        approvals,

        search,

        state,

        actor,

    ]);

    if (loading) {

        return <h2>Loading Approval History...</h2>;

    }

    return (

        <div className="page">

            <PageHeader
                eyebrow="Approval Audit"
                title="Approval History"
                subtitle="Track every mortgage approval decision made by the AI workflow, including reviewer, reasoning and approval timestamps."
            />

            <div style={{ marginTop: "12px" }} />

            <Card>

                <ApprovalHistoryToolbar

                    search={search}
                    setSearch={setSearch}

                    state={state}
                    setState={setState}

                    actor={actor}
                    setActor={setActor}

                    totalRecords={filteredApprovals.length}

                />

                {

                    filteredApprovals.length === 0 ?

                        (

                            <div
                                style={{
                                    padding: "70px 0",
                                    textAlign: "center",
                                    color: "var(--muted)",
                                }}
                            >

                                <h3
                                    style={{
                                        marginBottom: "10px",
                                        color: "var(--heading)",
                                    }}
                                >
                                    No approval history found
                                </h3>

                                <p>
                                    Completed approval decisions will appear here.
                                </p>

                            </div>

                        )

                        :

                        (

                            <ApprovalTable

                                approvals={filteredApprovals}

                            />

                        )

                }

            </Card>

        </div>

    );

}

export default ApprovalHistory;
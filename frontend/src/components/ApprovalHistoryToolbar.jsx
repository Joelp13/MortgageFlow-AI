import { Search } from "lucide-react";

function ApprovalHistoryToolbar({

    search,
    setSearch,

    state,
    setState,

    actor,
    setActor,

    totalRecords,

}) {

    return (

        <>

            <div
                style={{
                    display: "flex",
                    justifyContent: "space-between",
                    alignItems: "center",
                    marginBottom: "22px",
                }}
            >

                <div>

                    <h3
                        style={{
                            margin: 0,
                            color: "var(--heading)",
                            fontSize: "24px",
                            fontWeight: 700,
                        }}
                    >
                        Approval Decisions
                    </h3>

                    <p
                        style={{
                            marginTop: "6px",
                            color: "var(--muted)",
                            fontSize: "15px",
                        }}
                    >
                        {totalRecords} completed approvals
                    </p>

                </div>

            </div>

            <div
                style={{
                    display: "flex",
                    gap: "18px",
                    marginBottom: "28px",
                    flexWrap: "wrap",
                }}
            >

                <div
                    style={{
                        flex: 1,
                        minWidth: "340px",
                        position: "relative",
                    }}
                >

                    <Search
                        size={18}
                        style={{
                            position: "absolute",
                            left: "16px",
                            top: "15px",
                            color: "#64748B",
                        }}
                    />

                    <input

                        type="text"

                        placeholder="Search Record ID..."

                        value={search}

                        onChange={(e) =>
                            setSearch(e.target.value)
                        }

                        style={{

                            width: "100%",

                            padding: "14px 16px 14px 46px",

                            borderRadius: "12px",

                            border: "1px solid #CBD5E1",

                            fontSize: "15px",

                            outline: "none",

                        }}

                    />

                </div>

                <select

                    value={state}

                    onChange={(e) =>
                        setState(e.target.value)
                    }

                    style={{

                        width: "180px",

                        padding: "14px",

                        borderRadius: "12px",

                        border: "1px solid #CBD5E1",

                    }}

                >

                    <option value="">
                        All States
                    </option>

                    <option value="APPROVED">
                        Approved
                    </option>

                    <option value="REJECTED">
                        Rejected
                    </option>

                </select>

                <select

                    value={actor}

                    onChange={(e) =>
                        setActor(e.target.value)
                    }

                    style={{

                        width: "180px",

                        padding: "14px",

                        borderRadius: "12px",

                        border: "1px solid #CBD5E1",

                    }}

                >

                    <option value="">
                        All Actors
                    </option>

                    <option value="Verifier">
                        Verifier
                    </option>

                    <option value="Approval">
                        Approval
                    </option>

                </select>

            </div>

        </>

    );

}

export default ApprovalHistoryToolbar;
import { Search, Filter } from "lucide-react";

function ApplicationToolbar({

    search,
    setSearch,

    status,
    setStatus,

    category,
    setCategory,

    totalRecords,

}) {

    return (

        <div>

            <div
                style={{
                    display: "flex",
                    justifyContent: "space-between",
                    alignItems: "center",
                    marginBottom: "28px",
                    flexWrap: "wrap",
                    gap: "20px",
                }}
            >

                <div>

                    <h2
                        style={{
                            margin: 0,
                            color: "var(--heading)",
                            fontSize: "28px",
                            fontWeight: 700,
                        }}
                    >
                        Mortgage Applications
                    </h2>

                    <div
                        style={{
                            marginTop: "6px",
                            color: "var(--muted)",
                            fontSize: "15px",
                        }}
                    >
                        {totalRecords} active application{totalRecords !== 1 ? "s" : ""}
                    </div>

                </div>

                <div
                    style={{
                        display: "flex",
                        alignItems: "center",
                        gap: "8px",
                        color: "var(--muted)",
                        fontSize: "14px",
                        fontWeight: 600,
                    }}
                >

                    <Filter size={16} />

                    Filters

                </div>

            </div>

            <div
                style={{
                    display: "grid",
                    gridTemplateColumns: "1fr 220px 220px",
                    gap: "18px",
                    marginBottom: "34px",
                }}
            >

                <div
                    style={{
                        position: "relative",
                    }}
                >

                    <Search
                        size={18}
                        style={{
                            position: "absolute",
                            left: "18px",
                            top: "50%",
                            transform: "translateY(-50%)",
                            color: "var(--muted)",
                        }}
                    />

                    <input

                        type="text"

                        placeholder="Search record ID, owner or category..."

                        value={search}

                        onChange={(e) =>
                            setSearch(e.target.value)
                        }

                        style={{

                            width: "100%",

                            height: "52px",

                            paddingLeft: "48px",

                            paddingRight: "18px",

                            borderRadius: "14px",

                            border: "1px solid var(--border)",

                            background: "#FCFCFC",

                            outline: "none",

                            fontSize: "15px",

                            transition: ".2s",

                        }}

                    />

                </div>

                <select

                    value={status}

                    onChange={(e) =>
                        setStatus(e.target.value)
                    }

                    style={{

                        height: "52px",

                        borderRadius: "14px",

                        border: "1px solid var(--border)",

                        background: "#FCFCFC",

                        padding: "0 16px",

                        fontSize: "15px",

                        cursor: "pointer",

                    }}

                >

                    <option value="">All Status</option>

                    <option value="APPROVED">Approved</option>

                    <option value="INGESTED">In Progress</option>

                    <option value="RECEIVED">Received</option>

                    <option value="NEEDS_HUMAN">Needs Review</option>

                </select>

                <select

                    value={category}

                    onChange={(e) =>
                        setCategory(e.target.value)
                    }

                    style={{

                        height: "52px",

                        borderRadius: "14px",

                        border: "1px solid var(--border)",

                        background: "#FCFCFC",

                        padding: "0 16px",

                        fontSize: "15px",

                        cursor: "pointer",

                    }}

                >

                    <option value="">All Categories</option>

                    <option value="INTAKE">Intake</option>

                    <option value="RENEWAL">Renewal</option>

                    <option value="REVIEW">Review</option>

                </select>

            </div>

        </div>

    );

}

export default ApplicationToolbar;
function ApprovalToolbar({

    search,

    setSearch,

}) {

    return (

        <div
            style={{
                marginBottom: "24px",
            }}
        >

            <input

                type="text"

                placeholder="Search Record ID..."

                value={search}

                onChange={(event) =>
                    setSearch(event.target.value)
                }

                style={{
                    width: "100%",
                    padding: "12px",
                    border: "1px solid #CBD5E1",
                    borderRadius: "8px",
                    fontSize: "14px",
                }}

            />

        </div>

    );

}

export default ApprovalToolbar;
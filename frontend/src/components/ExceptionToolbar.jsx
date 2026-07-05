function ExceptionToolbar({

    search,

    setSearch,

}) {

    return (

        <div
            style={{
                display: "flex",
                gap: "20px",
                marginBottom: "25px",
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
                    flex: 1,
                    padding: "12px",
                    border: "1px solid #CBD5E1",
                    borderRadius: "8px",
                    fontSize: "14px",
                }}

            />

        </div>

    );

}

export default ExceptionToolbar;
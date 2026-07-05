import Navbar from "../components/Navbar";
import Sidebar from "../components/Sidebar";

function MainLayout({ children }) {

    return (

        <div
            style={{
                height: "100vh",
                display: "flex",
                flexDirection: "column",
                overflow: "hidden",
            }}
        >

            <Navbar />

            <div
                style={{
                    display: "flex",
                    flex: 1,
                    overflow: "hidden",
                }}
            >

                <Sidebar />

                <main
    style={{
        flex: 1,
        paddingTop: "24px",
paddingLeft: "40px",
paddingRight: "40px",
paddingBottom: "40px",
        background: "var(--background)",
        overflowY: "auto",
    }}
>

    <div
        style={{
            maxWidth: "1450px",
            width: "100%",
            margin: "0 auto",
        }}
    >
        {children}
    </div>

</main>

            </div>

        </div>

    );

}

export default MainLayout;
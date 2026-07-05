import { Routes, Route } from "react-router-dom";
import { Toaster } from "react-hot-toast";

import MainLayout from "./layouts/MainLayout";

import Dashboard from "./pages/Dashboard";
import Applications from "./pages/Applications";
import Upload from "./pages/Upload";
import Exceptions from "./pages/Exceptions";
import ApprovalHistory from "./pages/ApprovalHistory";
import ApplicationDetails from "./pages/ApplicationDetails";

function App() {

    return (

        <MainLayout>

            <Routes>

                <Route
                    path="/"
                    element={<Dashboard />}
                />

                <Route
                    path="/applications"
                    element={<Applications />}
                />

                <Route
                    path="/applications/:recordId"
                    element={<ApplicationDetails />}
                />

                <Route
                    path="/upload"
                    element={<Upload />}
                />

                <Route
                    path="/exceptions"
                    element={<Exceptions />}
                />

                <Route
                    path="/approval-history"
                    element={<ApprovalHistory />}
                />

            </Routes>

            <Toaster
                position="top-right"
                reverseOrder={false}
                gutter={12}
                toastOptions={{
                    duration: 3500,

                    style: {
                        borderRadius: "16px",
                        background: "#FFFFFF",
                        color: "#1E293B",
                        padding: "16px 20px",
                        border: "1px solid #E2E8F0",
                        boxShadow: "0 12px 32px rgba(15,23,42,.12)",
                        fontSize: "14px",
                        fontWeight: 500,
                    },

                    success: {
                        iconTheme: {
                            primary: "#22C55E",
                            secondary: "#FFFFFF",
                        },
                    },

                    error: {
                        iconTheme: {
                            primary: "#EF4444",
                            secondary: "#FFFFFF",
                        },
                    },

                    loading: {
                        iconTheme: {
                            primary: "#FF6B47",
                            secondary: "#FFFFFF",
                        },
                    },
                }}
            />

        </MainLayout>

    );

}

export default App;
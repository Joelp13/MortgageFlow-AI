import { useState } from "react";
import toast from "react-hot-toast";

import PageHeader from "../components/ui/PageHeader";
import Button from "../components/ui/Button";
import Card from "../components/ui/Card";

import FileDropZone from "../components/FileDropZone";
import FilePreview from "../components/FilePreview";
import UploadResult from "../components/UploadResult";
import AIWorkflowTimeline from "../components/AIWorkflowTimeline";

import { uploadFile } from "../api/uploadService";

function Upload() {

    const [selectedFile, setSelectedFile] = useState(null);

    const [processing, setProcessing] = useState(false);

    const [result, setResult] = useState(null);

    const [traces, setTraces] = useState([]);

    const [error, setError] = useState("");

    async function processFile() {

        if (!selectedFile) {

            toast.error("Please select a file.");

            return;

        }

        let loadingToast;

        try {

            setProcessing(true);

            setError("");

            setResult(null);

            loadingToast = toast.loading(
                "Uploading mortgage document..."
            );

            const response = await uploadFile(
                selectedFile
            );

            setResult(response);

            toast.dismiss(loadingToast);

            toast.success(
                `${selectedFile.name} uploaded successfully!`
            );

        }

        catch (ex) {

            console.error(ex);

            const message =
                ex.response?.data?.detail ||
                "Upload failed.";

            setError(message);

            if (loadingToast) {

                toast.dismiss(loadingToast);

            }

            toast.error(message);

        }

        finally {

            setProcessing(false);

        }

    }

    return (

        <div className="page">

            <PageHeader
                eyebrow="Document Ingestion"
                title="Upload Mortgage Documents"
                subtitle="Upload mortgage applications to begin AI processing, validation and approval workflow."
            />

            <div style={{ marginTop: "12px" }} />

            <Card>

                <div
                    style={{
                        display: "flex",
                        flexDirection: "column",
                        gap: "20px",
                        marginTop: "20px",
                        marginBottom: "20px",
                    }}
                >

                    <FileDropZone
                        onFileSelected={setSelectedFile}
                    />

                    <FilePreview
                        file={selectedFile}
                        onRemove={() => {
                            setSelectedFile(null);
                            setResult(null);
                            setError("");
                            setTraces([]);
                        }}
                    />

                </div>

                {

                    selectedFile && (

                        <div
                            style={{
                                marginTop: "20px",
                                display: "flex",
                                justifyContent: "flex-end",
                            }}
                        >

                            <Button
                                onClick={processFile}
                                disabled={processing}
                            >

                                {

                                    processing
                                        ? "Processing..."
                                        : "Process Application"

                                }

                            </Button>

                        </div>

                    )

                }

            </Card>

            <AIWorkflowTimeline
                traces={traces}
            />

            {

                error && (

                    <div
                        style={{
                            marginTop: "20px",
                            color: "#DC2626",
                            fontWeight: 600,
                        }}
                    >

                        {error}

                    </div>

                )

            }

            <UploadResult
                result={result}
            />

        </div>

    );

}

export default Upload;
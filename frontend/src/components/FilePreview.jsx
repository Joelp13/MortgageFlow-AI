import Card from "./ui/Card";

import {
    FileText,
    CheckCircle2,
    Trash2,
} from "lucide-react";

function FilePreview({

    file,
    onRemove,

}) {

    if (!file) {

        return null;

    }

    const extension =
        file.name.split(".").pop()?.toUpperCase();

    const size =
        file.size >= 1024 * 1024
            ? `${(file.size / (1024 * 1024)).toFixed(2)} MB`
            : `${(file.size / 1024).toFixed(1)} KB`;

    return (

        <Card
    style={{
        padding: "18px 24px",
    }}
>

            <div
                style={{
                    display: "flex",
                    justifyContent: "space-between",
                    alignItems: "center",
                    gap: "24px",
                    flexWrap: "wrap",
                }}
            >

                <div
                    style={{
                        display: "flex",
                        alignItems: "center",
                        gap: "18px",
                    }}
                >

                    <div
                        style={{
                            width: "48px",
                            height: "48px",
                            borderRadius: "16px",
                            background: "#FFF3EC",
                            display: "flex",
                            justifyContent: "center",
                            alignItems: "center",
                        }}
                    >

                        <FileText
                            size={24}
                            color="var(--primary)"
                        />

                    </div>

                    <div>

                        <div
                            style={{
                                fontSize: "18px",
                                fontWeight: 700,
                                color: "var(--heading)",
                                marginBottom: "6px",
                            }}
                        >

                            {file.name}

                        </div>

                        <div
                            style={{
                                color: "var(--muted)",
                                fontSize: "14px",
                                marginBottom: "10px",
                            }}
                        >

                            {extension} Document • {size}

                        </div>

                        <div
                            style={{
                                display: "flex",
                                alignItems: "center",
                                gap: "8px",
                                color: "#16A34A",
                                fontWeight: 600,
                                fontSize: "14px",
                            }}
                        >

                            <CheckCircle2 size={18} />

                            Ready for AI Processing

                        </div>

                    </div>

                </div>

                <button
    onClick={onRemove}
    style={{
        display: "flex",
        alignItems: "center",
        gap: "8px",
        border: "1px solid #E2E8F0",
        background: "white",
        padding: "10px 16px",
        borderRadius: "12px",
        cursor: "pointer",
        color: "#64748B",
        fontWeight: 600,
        transition: ".2s",
    }}
    onMouseEnter={(e) => {
        e.currentTarget.style.background = "#F8FAFC";
        e.currentTarget.style.borderColor = "#CBD5E1";
    }}
    onMouseLeave={(e) => {
        e.currentTarget.style.background = "white";
        e.currentTarget.style.borderColor = "#E2E8F0";
    }}
>

                    <Trash2 size={18} />

                    Remove

                </button>

            </div>

        </Card>

    );

}

export default FilePreview;
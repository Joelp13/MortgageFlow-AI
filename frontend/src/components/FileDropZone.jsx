import { UploadCloud } from "lucide-react";
import { useState } from "react";

function FileDropZone({ onFileSelected }) {

    const [hover, setHover] = useState(false);

    function handleChange(event) {

        const file = event.target.files[0];

        if (file) {

            onFileSelected(file);

        }

    }

    return (

        <label

            onMouseEnter={() => setHover(true)}
            onMouseLeave={() => setHover(false)}

            style={{

                display: "block",

                padding: "28px 28px",

                border: hover
                    ? "2px dashed var(--primary)"
                    : "2px dashed #CBD5E1",

                borderRadius: "20px",

                textAlign: "center",

                cursor: "pointer",

                background: hover
                    ? "#FFF9F6"
                    : "#FCFDFE",

                transition: "all .25s ease",

            }}

        >

            <div

                style={{

                    width: "64px",

                    height: "64px",

                    margin: "0 auto 18px",

                    borderRadius: "50%",

                    background: "#FFF3EC",

                    display: "flex",

                    justifyContent: "center",

                    alignItems: "center",

                }}

            >

                <UploadCloud

                    size={34}

                    color="var(--primary)"

                />

            </div>

            <h2

                style={{

                    margin: 0,

                    fontSize: "20px",

                    color: "var(--heading)",

                    fontWeight: 700,

                }}

            >

                Upload Mortgage Document

            </h2>

            <p

                style={{

                    marginTop: "14px",

                    marginBottom: "18px",

                    color: "var(--muted)",

                    fontSize: "16px",

                    lineHeight: 1.6,

                }}

            >

                Drag & drop your document here or browse from your computer.

            </p>

            <div

                style={{

                    display: "inline-block",

                    padding: "10px 22px",

                    borderRadius: "12px",

                    background: "var(--primary)",

                    color: "white",

                    fontWeight: 600,

                    fontSize: "15px",

                    boxShadow: "0 8px 18px rgba(255,106,61,.18)",

                    marginBottom: "30px",

                }}

            >

                Browse Files

            </div>

            <div

                style={{

                    display: "flex",

                    justifyContent: "center",

                    gap: "10px",

                    flexWrap: "wrap",

                }}

            >

                {["PDF", "EML", "JSON"].map(type => (

                    <span

                        key={type}

                        style={{

                            padding: "5px 12px",

                            borderRadius: "999px",

                            background: "#F8FAFC",

                            border: "1px solid #E2E8F0",

                            color: "#64748B",

                            fontSize: "12px",

                            fontWeight: 600,

                        }}

                    >

                        {type}

                    </span>

                ))}

            </div>

            <div

                style={{

                    marginTop: "18px",

                    color: "#94A3B8",

                    fontSize: "13px",

                }}

            >

                Maximum upload size: 20 MB

            </div>

            <input

                type="file"

                hidden

                accept=".pdf,.eml,.json"

                onChange={handleChange}

            />

        </label>

    );

}

export default FileDropZone;
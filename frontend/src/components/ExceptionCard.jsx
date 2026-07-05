import { useNavigate } from "react-router-dom";

import Card from "./ui/Card";
import Button from "./ui/Button";

function ExceptionCard({

    exception,

}) {

    const navigate = useNavigate();

    return (

        <Card>

            <div
                style={{
                    display: "flex",
                    justifyContent: "space-between",
                    alignItems: "flex-start",
                }}
            >

                <div>

                    <h3>

                        {exception.record_id}

                    </h3>

                    <p>

                        <strong>

                            Reason

                        </strong>

                    </p>

                    <p>

                        {exception.reason_code}

                    </p>

                    <p
                        style={{
                            color: "#64748B",
                        }}
                    >

                        {exception.message}

                    </p>

                </div>

                <Button

                    onClick={() =>
                        navigate(
                            `/applications/${exception.record_id}`
                        )
                    }

                >

                    Review

                </Button>

            </div>

        </Card>

    );

}

export default ExceptionCard;
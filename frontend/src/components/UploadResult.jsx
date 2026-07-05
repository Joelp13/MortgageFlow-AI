import Card from "./ui/Card";

import Button from "./ui/Button";

import { useNavigate } from "react-router-dom";

function UploadResult({

    result,

}) {

    const navigate = useNavigate();

    if (!result) {

        return null;

    }

    const record =

        result.workflow_results[0];

    return (

        <Card>

            <h2>

                Upload Complete

            </h2>

            <p>

                Processed Records:

                {" "}

                {result.processed_records}

            </p>

            {

                record &&

                <>

                    <p>

                        Record ID:

                        {" "}

                        <strong>

                            {record.record_id}

                        </strong>

                    </p>

                    <Button

                        onClick={() =>

                            navigate(

                                `/applications/${record.record_id}`

                            )

                        }

                    >

                        View Application

                    </Button>

                </>

            }

        </Card>

    );

}

export default UploadResult;
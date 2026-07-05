function ApprovalTable({

    approvals,

}) {

    return (

        <table className="application-table">

            <thead>

                <tr>

                    <th>Record ID</th>

                    <th>State</th>

                    <th>Actor</th>

                    <th>Reason</th>

                    <th>Timestamp</th>

                </tr>

            </thead>

            <tbody>

                {

                    approvals.map((approval) => (

                        <tr

                            key={approval.id}

                        >

                            <td>

                                <strong>

                                    {approval.record_id}

                                </strong>

                            </td>

                            <td>

                                {approval.state}

                            </td>

                            <td>

                                {approval.actor}

                            </td>

                            <td>

                                {approval.reason}

                            </td>

                            <td>

                                {

                                    new Date(

                                        approval.timestamp

                                    ).toLocaleString()

                                }

                            </td>

                        </tr>

                    ))

                }

            </tbody>

        </table>

    );

}

export default ApprovalTable;
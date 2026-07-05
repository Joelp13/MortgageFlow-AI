import api from "./api";

export async function getApprovalHistory() {

    const response = await api.get(
        "/approval-history"
    );

    return response.data;

}

export async function getApprovalHistoryByRecordId(
    recordId
) {

    const response = await api.get(
        `/approval-history/${recordId}`
    );

    return response.data;

}
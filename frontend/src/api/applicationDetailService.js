import api from "./api";

export async function getApplication(recordId) {

    const response = await api.get(
        `/applications/${recordId}`
    );

    return response.data;

}

export async function getAudit(recordId) {

    const response = await api.get(
        `/audit/${recordId}`
    );

    return response.data;

}

export async function getTraces(recordId) {

    const response = await api.get(
        `/traces/${recordId}`
    );

    return response.data;

}

export async function getApprovalHistory(recordId) {

    const response = await api.get(
        `/approval-history/${recordId}`
    );

    return response.data;

}

export async function getException(recordId) {

    try {

        const response = await api.get(
            `/exceptions/${recordId}`
        );

        return response.data;

    }

    catch {

        return [];

    }

}
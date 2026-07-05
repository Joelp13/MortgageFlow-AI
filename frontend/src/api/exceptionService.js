import api from "./api";

export async function getUnresolvedExceptions() {

    const response = await api.get(
        "/exceptions/unresolved"
    );

    return response.data;

}

export async function getAllExceptions() {

    const response = await api.get(
        "/exceptions"
    );

    return response.data;

}

export async function getException(recordId) {

    const response = await api.get(
        `/exceptions/${recordId}`
    );

    return response.data;

}
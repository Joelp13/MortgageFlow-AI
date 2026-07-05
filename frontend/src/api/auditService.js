import api from "./api";

export async function getAudit(recordId) {

    const response = await api.get(
        `/audit/${recordId}`
    );

    return response.data;

}
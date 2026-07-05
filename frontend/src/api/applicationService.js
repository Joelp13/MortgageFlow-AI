import api from "./api";

export const getApplications = async () => {
    const response = await api.get("/applications");
    return response.data;
};

export const getApplication = async (recordId) => {
    const response = await api.get(`/applications/${recordId}`);
    return response.data;
};

export const processApplication = async (application) => {
    const response = await api.post(
        "/applications/process",
        application
    );

    return response.data;
};
import api from "./api";

export async function getTrace(recordId) {

    const response = await api.get(

        `/traces/${recordId}`

    );

    return response.data;

}
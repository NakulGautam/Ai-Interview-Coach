import api from "../api/axios";

export const getInterviews = async () => {
  const response = await api.get(
    "/interviews"
  );

  return response.data;
};

export const createInterview = async (
  category
) => {
  const response = await api.post(
    "/interviews",
    {
      category,
    }
  );

  return response.data;
};
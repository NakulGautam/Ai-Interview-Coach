import api from "../api/axios";

export const sendMessage = async (
  data
) => {
  const response = await api.post(
    "/chat/message",
    data
  );

  return response.data;
};
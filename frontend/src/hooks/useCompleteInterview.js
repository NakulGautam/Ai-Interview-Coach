import { useMutation } from "@tanstack/react-query";
import api from "../api/axios";

export const useCompleteInterview = () => {
  return useMutation({
    mutationFn: async (interviewId) => {
      const { data } = await api.post(
        `/interviews/${interviewId}/complete`
      );

      return data;
    },
  });
};
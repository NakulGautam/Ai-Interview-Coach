import {
  useMutation,
  useQueryClient,
} from "@tanstack/react-query";
import api from "../api/axios";

export const useDeleteInterview = () => {
    const queryClient = useQueryClient();
  return useMutation({
    mutationFn: async (interviewId) => {
      const { data } = await api.delete(
        `/interviews/${interviewId}`
      );

      return data;
    },
    onSuccess: () => {
      queryClient.invalidateQueries({
        queryKey: ["interviews"],
      });
       queryClient.invalidateQueries({
    queryKey: ["analytics"],
       });
    },
  });
};
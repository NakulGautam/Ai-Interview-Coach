import { useMutation } from "@tanstack/react-query";

import {
  createInterview,
} from "../services/interviewService";

export const useCreateInterview = () => {
  return useMutation({
    mutationFn: createInterview,
  });
};
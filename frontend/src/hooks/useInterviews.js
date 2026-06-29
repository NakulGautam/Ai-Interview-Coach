import { useQuery } from "@tanstack/react-query";

import {
  getInterviews,
} from "../services/interviewService";

export const useInterviews = () => {
  return useQuery({
    queryKey: ["interviews"],
    queryFn: getInterviews,
  });
};
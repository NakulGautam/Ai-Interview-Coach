import { useMutation } from "@tanstack/react-query";

import {
  sendMessage,
} from "../services/chatService";

export const useSendMessage = () => {
  return useMutation({
    mutationFn: sendMessage,
  });
};
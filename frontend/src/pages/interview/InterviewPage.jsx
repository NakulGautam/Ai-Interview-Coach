import { useState } from "react";
import { useEffect } from "react";
import { useParams } from "react-router-dom";
import { useNavigate } from "react-router-dom";
import { useCompleteInterview } from "../../hooks/useCompleteInterview";

import ChatMessage from "../../components/interview/ChatMessage";

import { useSendMessage } from "../../hooks/useSendMessage";

function InterviewPage() {
    const navigate = useNavigate();

const completeMutation =
  useCompleteInterview();

  const { interviewId } =
    useParams();

  const [message, setMessage] =
    useState("");

const [messages, setMessages] =
  useState([
    {
      role: "assistant",
      content:
        "Welcome to your AI Interview. Please introduce yourself.",
    },
  ]);

    const handleSend = async () => {
  if (!message.trim()) return;

  const userMessage = {
    role: "user",
    content: message,
  };

  setMessages((prev) => [
    ...prev,
    userMessage,
  ]);

  const currentMessage = message;

  setMessage("");

  try {
    const response =
      await sendMutation.mutateAsync({
        interview_id: interviewId,
        message: currentMessage,
      });

    setMessages((prev) => [
  ...prev,
  {
    role: "assistant",
    content: response.response,
  },
]);
  } catch (error) {
    console.log(error);
  }
};

  const sendMutation =
    useSendMessage();

    const handleComplete =
  async () => {
    try {
      const feedback =
        await completeMutation.mutateAsync(
          interviewId
        );

      navigate(
        `/feedback/${interviewId}`,
        {
          state: feedback,
        }
      );
    } catch (error) {
      console.log(error);
    }
  };

  const handleLeaveInterview = async () => {

  const confirmed = window.confirm(
    "Leaving now will end this interview and generate feedback.\n\nContinue?"
  );

  if (!confirmed) return;

  try {

    const feedback =
      await completeMutation.mutateAsync(
        interviewId
      );

    navigate(
      `/feedback/${interviewId}`,
      {
        state: feedback,
        replace: true
      }
    );

  } catch (error) {
    console.log(error);
  }

};

  return (
    <div className="min-h-screen bg-slate-100 p-6">

      <div className="max-w-4xl mx-auto">

        <h1 className="text-3xl font-bold mb-6">
          Interview Room
        </h1>

        <div className="bg-white rounded-xl p-4 h-full  overflow-y-auto space-y-4">

          {messages.map(
            (msg, index) => (
              <ChatMessage
                key={index}
                role={msg.role}
                content={msg.content}max-h-md
              />
            )
          )}

        </div>

        <div className="flex gap-3 mt-4">

          <input
  value={message}
  onChange={(e) =>
    setMessage(e.target.value)
  }
  onKeyDown={(e) => {
    if (e.key === "Enter") {
      handleSend();
    }
  }}
  className="flex-1 border rounded-lg p-3"
  placeholder="Type your answer..."
/>

          <button
  onClick={handleSend}
  disabled={sendMutation.isPending}
  className="bg-black text-white px-6 rounded-lg"
>
  {sendMutation.isPending
    ? "Thinking..."
    : "Send"}
</button>

        </div>

        <button
  onClick={handleComplete}
  className="mt-4 bg-green-600 text-white px-6 py-2 rounded-lg"
>
  Complete Interview
</button>

<button
  onClick={handleLeaveInterview}
  className="mt-3 ml-3 bg-red-600 text-white px-6 py-2 rounded-lg hover:bg-red-700"
>
  Close Interview
</button>

      </div>

    </div>
  );
}

export default InterviewPage;
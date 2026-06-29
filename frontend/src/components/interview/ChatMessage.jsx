function ChatMessage({
  role,
  content,
}) {
  const isUser = role === "user";

  return (
    <div
      className={`flex ${
        isUser
          ? "justify-end"
          : "justify-start"
      }`}
    >
      <div
        className={`max-w-[70%] p-4 rounded-xl ${
          isUser
            ? "bg-black text-white"
            : "bg-white border"
        }`}
      >
        {content}
      </div>
    </div>
  );
}

export default ChatMessage;
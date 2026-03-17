import type { ChatResponse } from "@/lib/types";

export async function sendChatMessage(message: string): Promise<ChatResponse> {
  const response = await fetch("/api/chat", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      user_id: "u1",
      session_id: "s1",
      message,
    }),
  });

  if (!response.ok) {
    throw new Error("聊天请求失败");
  }

  return (await response.json()) as ChatResponse;
}

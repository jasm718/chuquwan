import type { ChatResponse, NavigationResult } from "@/lib/types";

export async function sendChatMessage(message: string, sessionId: string): Promise<ChatResponse> {
  const response = await fetch("/api/chat", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      user_id: "u1",
      session_id: sessionId,
      message,
    }),
  });

  if (!response.ok) {
    throw new Error("聊天请求失败");
  }

  return (await response.json()) as ChatResponse;
}

export async function createNavigationLink(input: {
  sessionId: string;
  planId?: string;
  destination: string;
}): Promise<NavigationResult> {
  const response = await fetch("/api/actions/navigation", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      session_id: input.sessionId,
      plan_id: input.planId,
      destination: input.destination,
      confirmed: true,
    }),
  });

  if (!response.ok) {
    throw new Error("生成导航链接失败");
  }

  return (await response.json()) as NavigationResult;
}

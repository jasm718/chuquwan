import { useState } from "react";

import { ChatInput } from "@/components/chat-input";
import { MessageList } from "@/components/message-list";
import { sendChatMessage } from "@/lib/api";
import type { ChatMessage } from "@/lib/types";

export function ChatShell() {
  const [messages, setMessages] = useState<ChatMessage[]>([
    {
      id: "welcome",
      role: "assistant",
      content:
        "说一句模糊的话，比如“周末想出去逛逛”，我会逐步补齐信息，并在校验天气、路线和地点状态后给你 2-3 个可执行方案。",
    },
  ]);
  const [isPending, setIsPending] = useState(false);

  async function handleSubmit(value: string) {
    setMessages((current) => [
      ...current,
      {
        id: `user-${current.length + 1}`,
        role: "user",
        content: value,
      },
    ]);

    setIsPending(true);
    try {
      const response = await sendChatMessage(value);
      setMessages((current) => [
        ...current,
        {
          id: `assistant-${current.length + 1}`,
          role: "assistant",
          content: response.message,
          plans: response.kind === "plans" ? response.plans ?? [] : undefined,
        },
      ]);
    } catch (error) {
      const message = error instanceof Error ? error.message : "请求失败";
      setMessages((current) => [
        ...current,
        {
          id: `assistant-${current.length + 1}`,
          role: "assistant",
          content: `出了点问题：${message}`,
        },
      ]);
    } finally {
      setIsPending(false);
    }
  }

  return (
    <main className="min-h-screen bg-slate-50 px-6 py-10 text-slate-900">
      <div className="mx-auto flex w-full max-w-5xl flex-col gap-8">
        <header className="space-y-3">
          <p className="text-sm font-medium uppercase tracking-[0.24em] text-slate-500">
            Travel Agent MVP
          </p>
          <div className="space-y-2">
            <h1 className="text-4xl font-semibold tracking-tight text-slate-950">
              出行 Agent
            </h1>
            <p className="max-w-3xl text-base leading-7 text-slate-600">
              这个版本会优先验证“渐进式追问 + 工具校验 + 候选方案输出”这条主链路。前端保持轻量，但已经可以直接连到后端 Agent。
            </p>
          </div>
        </header>

        <section className="rounded-[2rem] border border-slate-200 bg-slate-100/70 p-4 shadow-sm sm:p-6">
          <div className="flex flex-col gap-6">
            <MessageList messages={messages} />
            <ChatInput onSubmit={handleSubmit} disabled={isPending} />
          </div>
        </section>
      </div>
    </main>
  );
}

import { PlanCard } from "@/components/plan-card";
import type { ChatMessage } from "@/lib/types";

type MessageListProps = {
  messages: ChatMessage[];
};

export function MessageList({ messages }: MessageListProps) {
  return (
    <div className="flex flex-col gap-4">
      {messages.map((message) => (
        <div
          key={message.id}
          className={message.role === "user" ? "flex justify-end" : "flex justify-start"}
        >
          <div
            className={[
              "max-w-3xl rounded-3xl px-4 py-3",
              message.role === "user"
                ? "bg-slate-900 text-white"
                : "bg-white text-slate-900 shadow-sm ring-1 ring-slate-200",
            ].join(" ")}
          >
            <div className="space-y-4">
              <p className="whitespace-pre-wrap text-sm leading-7">{message.content}</p>
              {message.plans?.length ? (
                <div className="space-y-3">
                  {message.plans.map((plan, index) => (
                    <PlanCard
                      key={plan.id}
                      plan={plan}
                      emphasis={index === 0 ? "primary" : "secondary"}
                    />
                  ))}
                </div>
              ) : null}
            </div>
          </div>
        </div>
      ))}
    </div>
  );
}

import { PlanCard } from "@/components/plan-card";
import { Button } from "@/components/ui/button";
import type { CandidatePlan, ChatMessage } from "@/lib/types";

type MessageListProps = {
  messages: ChatMessage[];
  onOptionSelect: (value: string) => Promise<void>;
  onNavigate: (plan: CandidatePlan) => Promise<void>;
  isPending?: boolean;
};

export function MessageList({
  messages,
  onOptionSelect,
  onNavigate,
  isPending = false,
}: MessageListProps) {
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
              {message.navigation ? (
                <div className="rounded-2xl border border-slate-200 bg-slate-50 p-4 text-sm text-slate-700">
                  <div className="space-y-1">
                    <p className="font-medium text-slate-900">
                      {message.navigation.selected_plan_title ?? message.navigation.destination}
                    </p>
                    <p>目的地：{message.navigation.destination}</p>
                    <a
                      className="inline-flex text-sm font-medium text-slate-900 underline underline-offset-4"
                      href={message.navigation.url}
                      target="_blank"
                      rel="noreferrer"
                    >
                      打开导航链接
                    </a>
                  </div>
                </div>
              ) : null}
              {message.options?.length ? (
                <div className="flex flex-wrap gap-2">
                  {message.options.map((option) => (
                    <Button
                      key={`${message.id}-${option.value}`}
                      variant="outline"
                      className="rounded-2xl"
                      disabled={isPending}
                      onClick={() => void onOptionSelect(option.value)}
                    >
                      {option.label}
                    </Button>
                  ))}
                </div>
              ) : null}
              {message.plans?.length ? (
                <div className="space-y-3">
                  {message.plans.map((plan, index) => (
                    <PlanCard
                      key={plan.id}
                      plan={plan}
                      emphasis={index === 0 ? "primary" : "secondary"}
                      onNavigate={onNavigate}
                      isPending={isPending}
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

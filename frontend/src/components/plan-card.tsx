import { StatusBadges } from "@/components/status-badges";
import { Button } from "@/components/ui/button";
import type { CandidatePlan } from "@/lib/types";

type PlanCardProps = {
  plan: CandidatePlan;
  emphasis?: "primary" | "secondary";
  onNavigate?: (plan: CandidatePlan) => void;
  isPending?: boolean;
};

function humanizeMobility(mobility?: string | null) {
  const mapping: Record<string, string> = {
    walking: "步行",
    public_transit: "公共交通",
    "public_transit+shared_bike": "公共交通 + 共享单车",
    driving: "开车",
    bicycle: "自行车",
    taxi: "打车",
  };
  if (!mobility) return "待定";
  return mapping[mobility] ?? mobility;
}

export function PlanCard({
  plan,
  emphasis = "secondary",
  onNavigate,
  isPending = false,
}: PlanCardProps) {
  const toneClass = emphasis === "primary" ? "text-slate-200" : "text-slate-600";
  const chipClass =
    emphasis === "primary" ? "bg-white/10 text-slate-100" : "bg-slate-100 text-slate-600";

  return (
    <article
      className={[
        "rounded-3xl border p-5 shadow-sm",
        emphasis === "primary"
          ? "border-slate-900 bg-slate-950 text-white"
          : "border-slate-200 bg-white text-slate-900",
      ].join(" ")}
    >
      <div className="space-y-3">
        <div className="space-y-1">
          <p
            className={[
              "text-xs font-medium uppercase tracking-[0.2em]",
              emphasis === "primary" ? "text-slate-300" : "text-slate-500",
            ].join(" ")}
          >
            {plan.theme ?? "候选方案"}
          </p>
          <h3 className="text-xl font-semibold">{plan.title}</h3>
        </div>
        {plan.fit_reason ? (
          <p className={toneClass}>{plan.fit_reason}</p>
        ) : null}
        <div className="grid gap-2 text-sm sm:grid-cols-2">
          <div>推荐出行：{humanizeMobility(plan.recommended_mobility)}</div>
          <div>区域：{plan.area_or_route ?? "待定"}</div>
          <div>单程：{plan.estimated_one_way_travel_time ?? "待定"}</div>
          <div>负担：{plan.walking_or_riding_load ?? "待定"}</div>
          <div>时长：{plan.estimated_total_duration ?? "待定"}</div>
          <div>预算：{plan.estimated_budget ?? "待定"}</div>
        </div>
        {plan.stops?.length ? (
          <div className="flex flex-wrap gap-2">
            {plan.stops.map((stop) => (
              <span
                key={`${plan.id}-${stop}`}
                className={["rounded-full px-3 py-1 text-xs", chipClass].join(" ")}
              >
                {stop}
              </span>
            ))}
          </div>
        ) : null}
        <StatusBadges
          emphasis={emphasis}
          riskFlags={plan.risk_flags}
          verifiedFacts={plan.verified_facts}
          pendingConfirmations={plan.pending_confirmations}
        />
        <div className="pt-1">
          <Button
            className="rounded-2xl"
            variant={emphasis === "primary" ? "secondary" : "default"}
            disabled={isPending}
            onClick={() => onNavigate?.(plan)}
          >
            确认并生成导航
          </Button>
        </div>
      </div>
    </article>
  );
}

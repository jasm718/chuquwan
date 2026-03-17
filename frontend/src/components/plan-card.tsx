import { StatusBadges } from "@/components/status-badges";
import type { CandidatePlan } from "@/lib/types";

type PlanCardProps = {
  plan: CandidatePlan;
  emphasis?: "primary" | "secondary";
};

export function PlanCard({ plan, emphasis = "secondary" }: PlanCardProps) {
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
          <p className={emphasis === "primary" ? "text-slate-200" : "text-slate-600"}>
            {plan.fit_reason}
          </p>
        ) : null}
        <div className="grid gap-2 text-sm sm:grid-cols-2">
          <div>推荐出行：{plan.recommended_mobility ?? "待定"}</div>
          <div>区域：{plan.area_or_route ?? "待定"}</div>
        </div>
        <StatusBadges
          verifiedFacts={plan.verified_facts}
          pendingConfirmations={plan.pending_confirmations}
        />
      </div>
    </article>
  );
}

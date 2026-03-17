type StatusBadgesProps = {
  verifiedFacts?: string[];
  pendingConfirmations?: string[];
  riskFlags?: string[];
  emphasis?: "primary" | "secondary";
};

export function StatusBadges({
  verifiedFacts = [],
  pendingConfirmations = [],
  riskFlags = [],
  emphasis = "secondary",
}: StatusBadgesProps) {
  const verifiedClass =
    emphasis === "primary"
      ? "rounded-full bg-emerald-400/15 px-3 py-1 text-xs font-medium text-emerald-100"
      : "rounded-full bg-emerald-50 px-3 py-1 text-xs font-medium text-emerald-700";
  const pendingClass =
    emphasis === "primary"
      ? "rounded-full bg-amber-400/15 px-3 py-1 text-xs font-medium text-amber-100"
      : "rounded-full bg-amber-50 px-3 py-1 text-xs font-medium text-amber-700";
  const riskClass =
    emphasis === "primary"
      ? "rounded-full bg-rose-400/15 px-3 py-1 text-xs font-medium text-rose-100"
      : "rounded-full bg-rose-50 px-3 py-1 text-xs font-medium text-rose-700";

  return (
    <div className="space-y-2">
      {riskFlags.length ? (
        <div className="flex flex-wrap gap-2">
          {riskFlags.map((risk) => (
            <span key={`risk-${risk}`} className={riskClass}>
              风险提示 · {risk}
            </span>
          ))}
        </div>
      ) : null}
      {verifiedFacts.length ? (
        <div className="flex flex-wrap gap-2">
          {verifiedFacts.map((fact) => (
            <span key={`verified-${fact}`} className={verifiedClass}>
              已核实 · {fact}
            </span>
          ))}
        </div>
      ) : null}
      {pendingConfirmations.length ? (
        <div className="flex flex-wrap gap-2">
          {pendingConfirmations.map((item) => (
            <span key={`pending-${item}`} className={pendingClass}>
              待确认 · {item}
            </span>
          ))}
        </div>
      ) : null}
    </div>
  );
}

type StatusBadgesProps = {
  verifiedFacts?: string[];
  pendingConfirmations?: string[];
};

export function StatusBadges({
  verifiedFacts = [],
  pendingConfirmations = [],
}: StatusBadgesProps) {
  return (
    <div className="flex flex-wrap gap-2">
      {verifiedFacts.map((fact) => (
        <span
          key={`verified-${fact}`}
          className="rounded-full bg-emerald-50 px-3 py-1 text-xs font-medium text-emerald-700"
        >
          已核实 · {fact}
        </span>
      ))}
      {pendingConfirmations.map((item) => (
        <span
          key={`pending-${item}`}
          className="rounded-full bg-amber-50 px-3 py-1 text-xs font-medium text-amber-700"
        >
          待确认 · {item}
        </span>
      ))}
    </div>
  );
}

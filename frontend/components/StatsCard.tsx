type Color = "blue" | "green" | "amber" | "red" | "purple";

interface StatsCardProps {
  title: string;
  value: string | number;
  trend?: string;
  trendUp?: boolean | null;
  color: Color;
}

const colorMap: Record<Color, { bar: string; trend: string }> = {
  blue:   { bar: "bg-[#4f7ef8]",  trend: "text-[#6c8ffa]" },
  green:  { bar: "bg-[#22c27e]",  trend: "text-[#22c27e]" },
  amber:  { bar: "bg-[#f59e0b]",  trend: "text-[#f59e0b]" },
  red:    { bar: "bg-[#f05252]",  trend: "text-[#f05252]" },
  purple: { bar: "bg-[#a78bfa]",  trend: "text-[#a78bfa]" },
};

export default function StatsCard({ title, value, trend, trendUp, color }: StatsCardProps) {
  const c = colorMap[color];

  return (
    <div className="relative bg-[#161b27] border border-[#2a3148] rounded-[10px] px-3.5 py-3 overflow-hidden">
      {/* top accent bar */}
      <div className={`absolute top-0 left-0 right-0 h-0.5 rounded-t-[10px] ${c.bar}`} />

      <p className="text-[10px] font-semibold text-[#5a6278] uppercase tracking-[0.5px] mb-1.5">
        {title}
      </p>
      <p className="text-[22px] font-semibold text-[#e8eaf0] font-mono leading-none">
        {value}
      </p>
      {trend && (
        <div
          className={`flex items-center gap-1 mt-1.5 text-[10px] ${
            trendUp === null ? "text-[#5a6278]" : trendUp ? "text-[#22c27e]" : "text-[#f05252]"
          }`}
        >
          {trendUp !== null && (
            <svg
              viewBox="0 0 10 10"
              fill="currentColor"
              className={`w-2 h-2 ${trendUp ? "" : "rotate-180"}`}
            >
              <path d="M5 1l4 5H1z" />
            </svg>
          )}
          {trend}
        </div>
      )}
    </div>
  );
}
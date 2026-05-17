"use client";

import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  Tooltip,
  Legend,
} from "chart.js";
import { Bar } from "react-chartjs-2";

ChartJS.register(CategoryScale, LinearScale, BarElement, Tooltip, Legend);

interface DailyEntry {
  date: string;
  posted: number;
  failed: number;
}

interface Props {
  data: DailyEntry[];
}

const FALLBACK: DailyEntry[] = [
  { date: "Mon", posted: 14, failed: 2 },
  { date: "Tue", posted: 18, failed: 1 },
  { date: "Wed", posted: 12, failed: 3 },
  { date: "Thu", posted: 21, failed: 0 },
  { date: "Fri", posted: 19, failed: 2 },
  { date: "Sat", posted: 8,  failed: 1 },
  { date: "Sun", posted: 5,  failed: 0 },
];

export default function AnalyticsChart({ data }: Props) {
  const source = data?.length ? data : FALLBACK;

  const chartData = {
    labels: source.map((d) => d.date),
    datasets: [
      {
        label: "Posted",
        data: source.map((d) => d.posted),
        backgroundColor: "rgba(79,126,248,0.75)",
        borderRadius: 4,
        borderSkipped: false as const,
      },
      {
        label: "Failed",
        data: source.map((d) => d.failed),
        backgroundColor: "rgba(240,82,82,0.65)",
        borderRadius: 4,
        borderSkipped: false as const,
      },
    ],
  };

  const options = {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: { display: false },
      tooltip: {
        backgroundColor: "#1e2435",
        borderColor: "#2a3148",
        borderWidth: 1,
        titleColor: "#e8eaf0",
        bodyColor: "#8b92a8",
        titleFont: { family: "DM Sans", size: 11 },
        bodyFont: { family: "DM Mono", size: 11 },
      },
    },
    scales: {
      x: {
        grid: { color: "rgba(42,49,72,0.5)" },
        ticks: { color: "#5a6278", font: { family: "DM Mono", size: 10 } },
        border: { color: "transparent" },
      },
      y: {
        grid: { color: "rgba(42,49,72,0.5)", borderDash: [3, 3] },
        ticks: { color: "#5a6278", font: { family: "DM Mono", size: 10 } },
        border: { color: "transparent", dash: [3, 3] },
      },
    },
    animation: { duration: 700 },
  };

  return (
    <div className="bg-[#161b27] border border-[#2a3148] rounded-[10px] overflow-hidden">
      {/* Header */}
      <div className="flex items-center px-4 py-3 border-b border-[#2a3148]">
        <div>
          <p className="text-[13px] font-semibold text-[#e8eaf0]">Activity</p>
          <p className="text-[11px] text-[#5a6278]">Last 7 days</p>
        </div>
        <div className="ml-auto flex items-center gap-4">
          <div className="flex items-center gap-1.5">
            <div className="w-2 h-2 rounded-full bg-[#4f7ef8]" />
            <span className="text-[10px] text-[#8b92a8]">Posted</span>
          </div>
          <div className="flex items-center gap-1.5">
            <div className="w-2 h-2 rounded-full bg-[#f05252]" />
            <span className="text-[10px] text-[#8b92a8]">Failed</span>
          </div>
        </div>
      </div>

      {/* Chart */}
      <div className="px-4 py-3 h-32.5">
        <Bar data={chartData} options={options} />
      </div>
    </div>
  );
}
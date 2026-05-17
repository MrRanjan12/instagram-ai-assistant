import { Post } from "@/types/post";

const platformStyles: Record<string, { label: string; cls: string }> = {
  instagram: { label: "Instagram", cls: "bg-[rgba(225,48,108,0.15)] text-[#e1306c]" },
};

const statusStyles: Record<string, string> = {
  posted: "bg-[rgba(34,194,126,0.12)] text-[#22c27e]",
  pending: "bg-[rgba(245,158,11,0.12)] text-[#f59e0b]",
  failed: "bg-[rgba(240,82,82,0.12)] text-[#f05252]",
};

interface Props {
  post: Post;
}

export default function PostCard({ post }: Props) {
  // 🔹 Platform (fallback since backend doesn’t send it)
  const platform = "instagram";

  const plat = platformStyles[platform] ?? {
    label: "Unknown",
    cls: "bg-[#252c3d] text-[#8b92a8]",
  };

  const statusCls =
    statusStyles[post.status?.toLowerCase()] ??
    "bg-[#252c3d] text-[#8b92a8]";

  // 🔹 Use scheduled_time instead of created_at
  const timeAgo = post.scheduled_time
    ? new Date(post.scheduled_time).toLocaleTimeString([], {
        hour: "2-digit",
        minute: "2-digit",
      })
    : "—";

  return (
    <div className="bg-[#1e2435] border border-[#2a3148] rounded-[10px] p-3 hover:border-[#3a4460] hover:bg-[#252c3d] transition-all cursor-pointer group">
      
      {/* Image (your real data) */}
      {post.image_url && (
        <img
          src={post.image_url}
          alt="post"
          className="w-full h-40 object-cover rounded-md mb-2"
        />
      )}

      {/* Meta row */}
      <div className="flex items-center gap-2 mb-2">
        <span className={`text-[9px] font-semibold tracking-[0.5px] uppercase px-2 py-0.5 rounded-full ${plat.cls}`}>
          {plat.label}
        </span>

        <span className="text-[10px] text-[#5a6278] font-mono ml-auto">
          {timeAgo}
        </span>
      </div>

      {/* Caption instead of content */}
      <p className="text-[12px] text-[#8b92a8] leading-relaxed mb-2.5 line-clamp-2">
        {post.caption || "No caption"}
      </p>

      {/* Footer */}
      <div className="flex items-center gap-2">
        <span className={`text-[9px] font-semibold uppercase tracking-[0.4px] px-2 py-0.5 rounded-full ${statusCls}`}>
          {post.status}
        </span>

        {/* Placeholder engagement (since backend doesn't provide yet) */}
        <div className="flex items-center gap-3 ml-auto">
          <span className="text-[10px] text-[#5a6278] font-mono">
            ❤️ 0
          </span>
          <span className="text-[10px] text-[#5a6278] font-mono">
            🔁 0
          </span>
        </div>
      </div>
    </div>
  );
}
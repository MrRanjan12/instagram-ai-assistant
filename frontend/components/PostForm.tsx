"use client";

import { useState } from "react";
import { createPost } from "@/services/api";

interface Props {
  onSuccess?: () => void;
}

export default function PostForm({ onSuccess }: Props) {
  const [imageUrl, setImageUrl] = useState("");
  const [content, setContent] = useState("");
  const [schedule, setSchedule] = useState("now");
  const [scheduledTime, setScheduledTime] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleSubmit = async () => {
    if (!imageUrl.trim()) {
      setError("Image URL is required.");
      return;
    }

    try {
      setError("");
      setLoading(true);

      // 🔹 Convert schedule → ISO time
      let finalTime = new Date().toISOString();

      if (schedule === "scheduled" && scheduledTime) {
        finalTime = new Date(scheduledTime).toISOString();
      }

      await createPost({
        image_url: imageUrl,
        caption: content,
        scheduled_time: finalTime,
      });

      // Reset
      setImageUrl("");
      setContent("");
      setScheduledTime("");

      onSuccess?.();
    } catch (e) {
      setError("Failed to publish. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  const charLimit = 280;
  const remaining = charLimit - content.length;

  return (
    <div className="bg-[#161b27] border border-[#2a3148] rounded-[10px] overflow-hidden">
      
      {/* Header */}
      <div className="px-4 py-3 border-b border-[#2a3148]">
        <p className="text-[13px] font-semibold text-[#e8eaf0]">New Post</p>
        <p className="text-[11px] text-[#5a6278] mt-0.5">
          Schedule or publish immediately
        </p>
      </div>

      <div className="px-4 py-4 space-y-3.5">

        {/* 🔹 Image URL (NEW) */}
        <div>
          <label className="block text-[11px] font-medium text-[#8b92a8] mb-1.5">
            Image URL
          </label>
          <input
            type="text"
            value={imageUrl}
            onChange={(e) => setImageUrl(e.target.value)}
            placeholder="https://example.com/image.jpg"
            className="w-full bg-[#1e2435] border border-[#2a3148] rounded-[7px] px-3 py-2 text-[12px] text-[#e8eaf0] outline-none focus:border-[#4f7ef8]"
          />
        </div>

        {/* Content */}
        <div>
          <div className="flex items-center justify-between mb-1.5">
            <label className="text-[11px] font-medium text-[#8b92a8]">
              Caption
            </label>
            <span className={`text-[10px] font-mono ${remaining < 20 ? "text-[#f05252]" : "text-[#5a6278]"}`}>
              {remaining}
            </span>
          </div>

          <textarea
            value={content}
            onChange={(e) => setContent(e.target.value)}
            maxLength={charLimit}
            placeholder="Write your caption..."
            rows={4}
            className="w-full bg-[#1e2435] border border-[#2a3148] rounded-[7px] px-3 py-2.5 text-[12px] text-[#e8eaf0] outline-none focus:border-[#4f7ef8]"
          />
        </div>

        {/* Schedule */}
        <div>
          <label className="block text-[11px] font-medium text-[#8b92a8] mb-1.5">
            Publish
          </label>

          <select
            value={schedule}
            onChange={(e) => setSchedule(e.target.value)}
            className="w-full bg-[#1e2435] border border-[#2a3148] rounded-[7px] px-3 py-2 text-[12px] text-[#e8eaf0]"
          >
            <option value="now">Post immediately</option>
            <option value="scheduled">Schedule for later</option>
          </select>
        </div>

        {/* 🔹 Datetime picker (only when scheduled) */}
        {schedule === "scheduled" && (
          <input
            type="datetime-local"
            value={scheduledTime}
            onChange={(e) => setScheduledTime(e.target.value)}
            className="w-full bg-[#1e2435] border border-[#2a3148] rounded-[7px] px-3 py-2 text-[12px] text-[#e8eaf0]"
          />
        )}

        {error && (
          <p className="text-[11px] text-[#f05252] bg-[rgba(240,82,82,0.08)] border border-[rgba(240,82,82,0.2)] rounded-md px-3 py-2">
            {error}
          </p>
        )}

        {/* Submit */}
        <button
          onClick={handleSubmit}
          disabled={loading}
          className="w-full py-2.5 bg-[#4f7ef8] hover:bg-[#6c8ffa] disabled:opacity-50 text-white text-[13px] font-semibold rounded-[7px]"
        >
          {loading ? "Publishing..." : "Publish Post"}
        </button>
      </div>
    </div>
  );
}
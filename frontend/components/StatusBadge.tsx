import { PostStatus } from "@/types/post";

export default function StatusBadge({ status }: { status: PostStatus }) {
  const styles = {
    posted: "bg-green-100 text-green-700",
    pending: "bg-yellow-100 text-yellow-700",
    failed: "bg-red-100 text-red-700",
  };

  return (
    <span className={`px-2 py-1 rounded-md text-xs font-medium ${styles[status]}`}>
      {status}
    </span>
  );
}
import { Post } from "@/types/post";

const BASE_URL = "http://127.0.0.1:8000";

const REQUEST_OPTIONS: RequestInit = {
  cache: "no-store",
  next: { revalidate: 0 },
  headers: {
    "Cache-Control": "no-cache, no-store, must-revalidate",
    "Pragma": "no-cache",
    "Expires": "0",
  },
};

export async function getPosts(): Promise<Post[]> {
  const res = await fetch(`${BASE_URL}/posts/`, REQUEST_OPTIONS);
  if (!res.ok) throw new Error("Failed to fetch posts");
  return res.json();
}

export async function getAnalytics() {
  const res = await fetch(`${BASE_URL}/analytics/`, REQUEST_OPTIONS);
  if (!res.ok) throw new Error("Failed to fetch analytics");
  return res.json();
}

export async function getDailyAnalytics() {
  const res = await fetch(`${BASE_URL}/analytics/daily`, REQUEST_OPTIONS);
  if (!res.ok) throw new Error("Failed to fetch daily analytics");
  return res.json();
}

export async function createPost(data: { image_url: string; caption?: string; scheduled_time: string; }) {
  const res = await fetch(`${BASE_URL}/posts/`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });
  if (!res.ok) throw new Error("Failed to create post");
  return res.json();
}
"use client";

import { useMemo, useEffect } from "react";
import { useRouter } from "next/navigation"; // ✅ Added for router control
import useSWR from 'swr';
import { getPosts, getAnalytics, getDailyAnalytics } from "@/services/api";
import { Post } from "@/types/post";
import Sidebar from "@/components/Sidebar";
import Topbar from "@/components/Topbar";
import StatsCard from "@/components/StatsCard";
import AnalyticsChart from "@/components/AnalyticsChart";
import PostCard from "@/components/PostCard";
import PostForm from "@/components/PostForm";

export default function Dashboard() {
  const router = useRouter(); // ✅ Initialize router

  // 1. Combined Fetcher Logic
  const fetchAllData = async () => {
    try {
      const [postsData, analyticsData, dailyData] = await Promise.all([
        getPosts(),
        getAnalytics(),
        getDailyAnalytics(),
      ]);
      return { posts: postsData, analytics: analyticsData, daily: dailyData };
    } catch (err) {
      console.error("Dashboard Fetch Error:", err);
      throw err;
    }
  };

  // 2. Production SWR Config
  const { data, isLoading, mutate } = useSWR('dashboard-data', fetchAllData, {
    refreshInterval: 10000,
    revalidateOnFocus: true,
    revalidateOnReconnect: true,
    dedupingInterval: 2000,
  });

  // 🔥 3. THE "HARD REFRESH" OBSERVER
  useEffect(() => {
    const forceUpdate = () => {
      console.log("🔄 Forcing Full Data & Router Sync...");
      mutate();           // Refreshes SWR Data
      router.refresh();    // Invalidates Next.js Router Cache
    };

    const onPageShow = (event: PageTransitionEvent) => {
      // event.persisted is true if page is loaded from Back/Forward cache
      if (event.persisted || (window.performance?.getEntriesByType("navigation")[0] as PerformanceNavigationTiming)?.type === "back_forward") {
        forceUpdate();
      }
    };

    window.addEventListener("focus", forceUpdate);
    window.addEventListener("pageshow", onPageShow);

    return () => {
      window.removeEventListener("focus", forceUpdate);
      window.removeEventListener("pageshow", onPageShow);
    };
  }, [mutate, router]);

  // 4. Data Mapping
  const posts: Post[] = data?.posts ?? [];
  const analytics = data?.analytics ?? null;
  const chartData = data?.daily ?? [];

  // 5. Memoized Stats (remains the same)
  const stats = useMemo(() => [
    { title: "Total Posts", value: analytics?.total_posts ?? 0, trend: "+12% this week", trendUp: true, color: "blue" as const },
    { title: "Posted", value: analytics?.posted ?? 0, trend: "8 today", trendUp: true, color: "green" as const },
    { title: "Pending", value: analytics?.pending ?? 0, trend: "Scheduled", trendUp: null, color: "amber" as const },
    { title: "Failed", value: analytics?.failed ?? 0, trend: "2 retrying", trendUp: false, color: "red" as const },
    { title: "Success Rate", value: `${analytics?.success_rate ?? 0}%`, trend: "vs 81% last wk", trendUp: true, color: "purple" as const },
  ], [analytics]);

  return (
    <div className="flex h-screen bg-[#0f1117] overflow-hidden">
      <Sidebar />
      <div className="flex flex-col flex-1 min-w-0 overflow-hidden">
        <Topbar />
        <main className="flex-1 overflow-y-auto p-5 space-y-4 scrollbar-thin scrollbar-thumb-[#2a3148]">
          <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-5 gap-3">
            {stats.map((s) => (
              <StatsCard key={s.title} {...s} />
            ))}
          </div>

          <div className="grid grid-cols-1 xl:grid-cols-[300px_1fr] gap-4 items-start">
            <PostForm onSuccess={() => mutate()} />
            <div className="space-y-4">
              <AnalyticsChart data={chartData} />
              <div>
                <div className="flex items-center gap-2 mb-3">
                  <h2 className="text-[13px] font-semibold text-[#e8eaf0]">Recent Posts</h2>
                  <span className="text-[10px] text-[#8b92a8] bg-[#1e2435] border border-[#2a3148] rounded-full px-2 py-0.5 font-mono">
                    {posts.length}
                  </span>
                </div>
                {isLoading && !data ? (
                  <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
                    {[...Array(4)].map((_, i) => (
                      <div key={i} className="h-32 rounded-[10px] bg-[#1e2435] border border-[#2a3148] animate-pulse" />
                    ))}
                  </div>
                ) : posts.length === 0 ? (
                  <div className="flex flex-col items-center justify-center py-16 text-[#5a6278]">
                    <p className="text-sm">No posts yet. Create your first one.</p>
                  </div>
                ) : (
                  <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
                    {posts.map((post) => (
                      <PostCard key={post.id} post={post} />
                    ))}
                  </div>
                )}
              </div>
            </div>
          </div>
        </main>
      </div>
    </div>
  );
}
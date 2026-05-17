export default function Loading() {
  return (
    <div className="flex bg-(--color-bg-base) min-h-screen">
      
      {/* Sidebar Skeleton */}
      <div className="w-55 border-r border-(--color-border) p-4 space-y-4">
        <div className="h-8 w-32 shimmer" />
        <div className="space-y-2">
          <div className="h-6 shimmer" />
          <div className="h-6 shimmer" />
          <div className="h-6 shimmer" />
        </div>
      </div>

      {/* Main */}
      <div className="flex-1 p-6 space-y-6">

        {/* Topbar */}
        <div className="flex justify-between items-center">
          <div className="h-6 w-40 shimmer" />
          <div className="h-8 w-48 shimmer" />
        </div>

        {/* Stats Cards */}
        <div className="grid md:grid-cols-5 gap-4">
          {Array.from({ length: 5 }).map((_, i) => (
            <div key={i} className="h-20 shimmer rounded-[10px]" />
          ))}
        </div>

        {/* Content Layout */}
        <div className="grid lg:grid-cols-3 gap-6">

          {/* Left panel */}
          <div className="space-y-4">
            <div className="h-64 shimmer rounded-[10px]" />
            <div className="h-48 shimmer rounded-[10px]" />
          </div>

          {/* Posts */}
          <div className="lg:col-span-2 grid sm:grid-cols-2 gap-4">
            {Array.from({ length: 6 }).map((_, i) => (
              <div key={i} className="h-40 shimmer rounded-[10px]" />
            ))}
          </div>

        </div>
      </div>
    </div>
  );
}
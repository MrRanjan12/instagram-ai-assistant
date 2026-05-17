"use client";

import { useState } from "react";

export default function Topbar() {
  const [query, setQuery] = useState("");

  return (
    <header className="flex items-center gap-3 px-5 py-3.5 border-b border-[#2a3148] bg-[#161b27] shrink-0">
      <div>
        <h1 className="text-[15px] font-semibold text-[#e8eaf0]">Dashboard</h1>
        <p className="text-[11px] text-[#5a6278] font-mono">/ workspace / overview</p>
      </div>

      <div className="flex-1" />

      {/* Search */}
      <div className="flex items-center gap-2 bg-[#1e2435] border border-[#2a3148] rounded-[7px] px-3 py-1.5 w-48 group focus-within:border-[#4f7ef8] transition-colors">
        <svg
          className="w-3 h-3 text-[#5a6278] shrink-0"
          viewBox="0 0 16 16"
          fill="currentColor"
        >
          <path d="M10.5 9.5 14 13l-1 1-3.5-3.5a5 5 0 111-1zM7 10a3 3 0 100-6 3 3 0 000 6z" />
        </svg>
        <input
          type="text"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder="Search posts..."
          className="bg-transparent border-none outline-none text-[12px] text-[#8b92a8] placeholder-[#5a6278] w-full font-sans"
        />
      </div>

      {/* Notifications */}
      <button className="relative w-8 h-8 rounded-[7px] flex items-center justify-center border border-[#2a3148] bg-[#1e2435] hover:bg-[#252c3d] transition-colors">
        <svg className="w-3.75 h-3.75 text-[#8b92a8]" viewBox="0 0 16 16" fill="currentColor">
          <path d="M8 1a5 5 0 00-5 5v3l-1.5 2.5h13L13 9V6a5 5 0 00-5-5zm0 14a2 2 0 002-2H6a2 2 0 002 2z" />
        </svg>
        <span className="absolute top-1.5 right-1.5 w-1.5 h-1.5 bg-[#4f7ef8] rounded-full border-[1.5px] border-[#161b27]" />
      </button>

      {/* Calendar */}
      <button className="w-8 h-8 rounded-[7px] flex items-center justify-center border border-[#2a3148] bg-[#1e2435] hover:bg-[#252c3d] transition-colors">
        <svg className="w-3.75 h-3.75 text-[#8b92a8]" viewBox="0 0 16 16" fill="currentColor">
          <path d="M13 2H3a1 1 0 00-1 1v10a1 1 0 001 1h10a1 1 0 001-1V3a1 1 0 00-1-1zm-6 8H4V9h3zm5 0H8V9h4zm0-3H4V6h8z" />
        </svg>
      </button>

      {/* Avatar */}
      <div className="w-8 h-8 rounded-full bg-linear-to-br from-[#4f7ef8] to-[#a78bfa] flex items-center justify-center text-[11px] font-semibold text-white cursor-pointer shrink-0">
        JD
      </div>
    </header>
  );
}
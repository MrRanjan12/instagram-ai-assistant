"use client";

import { useState } from "react";
import Link from "next/link";

const navSections = [
  {
    label: "Workspace",
    items: [
      {
        label: "Dashboard",
        href: "/dashboard",
        icon: (
          <svg viewBox="0 0 16 16" fill="currentColor" className="w-3.75 h-3.75">
            <path d="M1 1h6v6H1zm8 0h6v6H9zM1 9h6v6H1zm8 0h6v6H9z" />
          </svg>
        ),
        badge: null,
      },
      {
        label: "All Posts",
        href: "/posts",
        icon: (
          <svg viewBox="0 0 16 16" fill="currentColor" className="w-3.75 h-3.75">
            <path d="M2 2h12v2H2zm0 4h12v2H2zm0 4h8v2H2z" />
          </svg>
        ),
        badge: "24",
      },
      {
        label: "Scheduled",
        href: "/scheduled",
        icon: (
          <svg viewBox="0 0 16 16" fill="currentColor" className="w-3.75 h-3.75">
            <path d="M8 1a7 7 0 100 14A7 7 0 008 1zm0 2a5 5 0 110 10A5 5 0 018 3zm0 2v4l3 2-1 1.5L7 11V5z" />
          </svg>
        ),
        badge: null,
      },
      {
        label: "Drafts",
        href: "/drafts",
        icon: (
          <svg viewBox="0 0 16 16" fill="currentColor" className="w-3.75 h-3.75">
            <path d="M2 2h9l3 3v9H2V2zm8 0v3h3" />
          </svg>
        ),
        badge: null,
      },
    ],
  },
  {
    label: "Analytics",
    items: [
      {
        label: "Reports",
        href: "/reports",
        icon: (
          <svg viewBox="0 0 16 16" fill="currentColor" className="w-3.75 h-3.75">
            <path d="M1 12V4l4 4 3-4 4 5 3-3v6H1z" />
          </svg>
        ),
        badge: null,
      },
      {
        label: "Insights",
        href: "/insights",
        icon: (
          <svg viewBox="0 0 16 16" fill="currentColor" className="w-3.75 h-3.75">
            <path d="M8 1l2 5h5l-4 3 2 5-5-4-5 4 2-5-4-3h5z" />
          </svg>
        ),
        badge: null,
      },
    ],
  },
  {
    label: "Settings",
    items: [
      {
        label: "Platforms",
        href: "/platforms",
        icon: (
          <svg viewBox="0 0 16 16" fill="currentColor" className="w-3.75 h-3.75">
            <path d="M8 1a7 7 0 100 14A7 7 0 008 1zm0 2a5 5 0 110 10A5 5 0 018 3zm0 2a3 3 0 100 6 3 3 0 000-6z" />
          </svg>
        ),
        badge: null,
      },
      {
        label: "Settings",
        href: "/settings",
        icon: (
          <svg viewBox="0 0 16 16" fill="currentColor" className="w-3.75 h-3.75">
            <path d="M7 1h2v2H7zm4.2 1.1 1.4 1.4-1.4 1.4-1.4-1.4zm-8.8 0 1.4 1.4-1.4 1.4-1.4-1.4zM1 7h2v2H1zm12 0h2v2h-2zM2.4 11.1l1.4-1.4 1.4 1.4-1.4 1.4zm9.2 0 1.4-1.4 1.4 1.4-1.4 1.4zM7 13h2v2H7z" />
          </svg>
        ),
        badge: null,
      },
    ],
  },
];

export default function Sidebar() {
  const [active, setActive] = useState("Dashboard");

  return (
    <aside className="w-55 shrink-0 bg-[#161b27] border-r border-[#2a3148] flex flex-col h-screen">
      {/* Logo */}
      <div className="px-4.5 py-5 border-b border-[#2a3148] flex items-center gap-2.5">
        <div className="w-7 h-7 bg-[#4f7ef8] rounded-lg flex items-center justify-center shrink-0">
          <svg viewBox="0 0 16 16" fill="white" className="w-3.5 h-3.5">
            <path d="M2 2h5v5H2zm7 0h5v5H9zM2 9h5v5H2zm7 0h5v5H9z" opacity="0.4" />
            <path d="M3 3h3v3H3zm7 0h3v3h-3zM3 10h3v3H3zm7 0h3v3h-3z" />
          </svg>
        </div>
        <div>
          <p className="text-[14px] font-semibold text-[#e8eaf0] tracking-tight leading-none">
            PostFlow
          </p>
          <span className="text-[9px] font-mono text-[#6c8ffa] bg-[rgba(79,126,248,0.12)] px-1.5 py-0.5 rounded tracking-widest mt-0.5 inline-block">
            PRO
          </span>
        </div>
      </div>

      {/* Nav */}
      <nav className="flex-1 overflow-y-auto px-2.5 py-3 space-y-1">
        {navSections.map((section) => (
          <div key={section.label} className="mb-2">
            <p className="text-[10px] font-semibold text-[#5a6278] tracking-[1px] uppercase px-2 mb-1">
              {section.label}
            </p>
            {section.items.map((item) => (
              <Link
                key={item.label}
                href={item.href}
                onClick={() => setActive(item.label)}
                className={`flex items-center gap-2.5 px-2.5 py-2 rounded-[7px] text-[13px] transition-all mb-0.5 group ${
                  active === item.label
                    ? "bg-[rgba(79,126,248,0.12)] text-[#6c8ffa] font-medium"
                    : "text-[#8b92a8] hover:bg-[#1e2435] hover:text-[#e8eaf0]"
                }`}
              >
                <span className="opacity-80">{item.icon}</span>
                <span className="flex-1">{item.label}</span>
                {item.badge && (
                  <span className="text-[10px] bg-[#4f7ef8] text-white rounded-full px-1.5 py-0.5 font-mono">
                    {item.badge}
                  </span>
                )}
              </Link>
            ))}
          </div>
        ))}
      </nav>

      {/* User Footer */}
      <div className="p-2.5 border-t border-[#2a3148]">
        <div className="flex items-center gap-2.5 px-2.5 py-2 rounded-[7px] hover:bg-[#1e2435] cursor-pointer transition-colors">
          <div className="w-7.5 h-7.5 rounded-full bg-linear-to-br from-[#4f7ef8] to-[#a78bfa] flex items-center justify-center text-[11px] font-semibold text-white shrink-0">
            JD
          </div>
          <div className="flex-1 min-w-0">
            <p className="text-[12px] font-medium text-[#e8eaf0] truncate">Jordan Davis</p>
            <p className="text-[10px] text-[#5a6278]">Admin</p>
          </div>
          <div className="w-2 h-2 rounded-full bg-[#22c27e] shrink-0" />
        </div>
      </div>
    </aside>
  );
}
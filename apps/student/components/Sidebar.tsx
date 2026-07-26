'use client';

import React from 'react';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { 
  LayoutDashboard, 
  Bot, 
  User, 
  Link2, 
  Bell, 
  Settings, 
  GraduationCap,
  Sparkles,
  LogOut,
  ChevronRight
} from 'lucide-react';

export function StudentSidebar() {
  const pathname = usePathname();

  const navItems = [
    { name: 'Dashboard', href: '/', icon: LayoutDashboard },
    { name: 'AI Chat Assistant', href: '/chat', icon: Bot, badge: 'RAG Pro' },
    { name: 'Integrations & ERP', href: '/connections', icon: Link2, badge: '3 Active' },
    { name: 'Notifications', href: '/notifications', icon: Bell, unread: 4 },
    { name: 'Student Profile', href: '/profile', icon: User },
    { name: 'Settings', href: '/settings', icon: Settings },
  ];

  if (pathname === '/login') return null;

  return (
    <aside className="w-64 bg-slate-950 border-r border-slate-800/80 flex flex-col justify-between p-4 min-h-screen text-slate-200">
      <div className="space-y-6">
        {/* Brand & University Header */}
        <div className="flex items-center space-x-3 px-2 py-1">
          <div className="h-10 w-10 rounded-xl bg-gradient-to-tr from-indigo-600 via-purple-600 to-pink-500 flex items-center justify-center shadow-lg shadow-indigo-500/20">
            <GraduationCap className="h-5 w-5 text-white" />
          </div>
          <div>
            <h2 className="font-bold text-sm bg-gradient-to-r from-white via-slate-200 to-indigo-300 bg-clip-text text-transparent">
              CampusAI
            </h2>
            <p className="text-[11px] text-indigo-400 font-medium flex items-center gap-1">
              <Sparkles className="w-3 h-3 inline" /> Stanford University
            </p>
          </div>
        </div>

        {/* Navigation Items */}
        <nav className="space-y-1">
          {navItems.map((item) => {
            const isActive = pathname === item.href;
            const Icon = item.icon;

            return (
              <Link
                key={item.href}
                href={item.href}
                className={`flex items-center justify-between px-3 py-2.5 rounded-lg text-xs font-medium transition-all group ${
                  isActive
                    ? 'bg-gradient-to-r from-indigo-600/30 to-purple-600/20 text-white border border-indigo-500/30 shadow-md shadow-indigo-950/50'
                    : 'text-slate-400 hover:text-slate-100 hover:bg-slate-900/80'
                }`}
              >
                <div className="flex items-center space-x-2.5">
                  <Icon className={`w-4 h-4 transition-colors ${isActive ? 'text-indigo-400' : 'text-slate-400 group-hover:text-indigo-400'}`} />
                  <span>{item.name}</span>
                </div>
                {item.badge && (
                  <span className="text-[10px] px-2 py-0.5 rounded-full bg-indigo-500/20 text-indigo-300 font-semibold border border-indigo-500/30">
                    {item.badge}
                  </span>
                )}
                {item.unread && (
                  <span className="text-[10px] px-1.5 py-0.5 rounded-full bg-red-500/20 text-red-400 font-semibold border border-red-500/30">
                    {item.unread}
                  </span>
                )}
              </Link>
            );
          })}
        </nav>
      </div>

      {/* User Card & Logout */}
      <div className="pt-4 border-t border-slate-800/80 space-y-3">
        <div className="flex items-center justify-between p-2 rounded-lg bg-slate-900/60 border border-slate-800/60">
          <div className="flex items-center space-x-2.5">
            <div className="w-8 h-8 rounded-full bg-gradient-to-r from-indigo-500 to-purple-500 flex items-center justify-center font-bold text-xs text-white">
              SZ
            </div>
            <div className="text-left">
              <p className="text-xs font-semibold text-slate-100">Shubham Zende</p>
              <p className="text-[10px] text-slate-400">CS • Year 3</p>
            </div>
          </div>
          <Link href="/login" className="text-slate-400 hover:text-red-400 p-1 transition">
            <LogOut className="w-4 h-4" />
          </Link>
        </div>
      </div>
    </aside>
  );
}

export default StudentSidebar;

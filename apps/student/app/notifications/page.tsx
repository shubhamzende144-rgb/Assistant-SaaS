'use client';

import React, { useState } from 'react';
import { StudentSidebar } from '../../components/Sidebar';
import { 
  Bell, 
  BookOpen, 
  Calendar, 
  AlertTriangle, 
  Info, 
  CheckCircle2, 
  Trash2,
  Clock,
  Sparkles
} from 'lucide-react';

export default function StudentNotificationsPage() {
  const [filter, setFilter] = useState<'all' | 'unread'>('all');
  const [notifications, setNotifications] = useState([
    {
      id: '1',
      title: 'CS301 Midterm Exam Room Announced',
      message: 'CS301 Midterm Exam is scheduled for Nov 14 in Auditorium B2 at 10:00 AM.',
      category: 'Exam Alert',
      time: '10 mins ago',
      unread: true,
      icon: Calendar,
      color: 'indigo'
    },
    {
      id: '2',
      title: 'Library Book Return Reminder',
      message: "Your issued book 'Database System Concepts' is due in 3 days (Nov 17).",
      category: 'Library ERP',
      time: '2 hours ago',
      unread: true,
      icon: BookOpen,
      color: 'amber'
    },
    {
      id: '3',
      title: 'ChromaDB Vector Index Updated',
      message: 'New syllabus document CS310_AI_RAG_Lab_Manual.pdf has been indexed.',
      category: 'RAG Knowledge',
      time: 'Yesterday',
      unread: false,
      icon: Sparkles,
      color: 'purple'
    },
    {
      id: '4',
      title: 'Oracle ERP Sync Complete',
      message: 'Your latest attendance for CS305 (92.5%) has been synchronized.',
      category: 'ERP Sync',
      time: '2 days ago',
      unread: false,
      icon: CheckCircle2,
      color: 'emerald'
    }
  ]);

  const markAllRead = () => {
    setNotifications(prev => prev.map(n => ({ ...n, unread: false })));
  };

  const deleteNotification = (id: string) => {
    setNotifications(prev => prev.filter(n => n.id !== id));
  };

  const filtered = filter === 'unread' ? notifications.filter(n => n.unread) : notifications;

  return (
    <div className="flex min-h-screen bg-slate-950 text-slate-100 font-sans">
      <StudentSidebar />

      <main className="flex-1 p-8 space-y-8 overflow-y-auto">
        <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
          <div className="space-y-1">
            <h1 className="text-2xl font-bold flex items-center gap-2">
              <Bell className="w-5 h-5 text-indigo-400" /> Notifications & Alerts
            </h1>
            <p className="text-xs text-slate-400">Stay updated on exam timetables, ERP syncs, and library book returns.</p>
          </div>

          <div className="flex items-center gap-3">
            <div className="flex items-center p-1 rounded-xl bg-slate-900 border border-slate-800 text-xs">
              <button
                onClick={() => setFilter('all')}
                className={`px-3 py-1.5 rounded-lg transition font-medium ${filter === 'all' ? 'bg-indigo-600 text-white' : 'text-slate-400'}`}
              >
                All Notifications ({notifications.length})
              </button>
              <button
                onClick={() => setFilter('unread')}
                className={`px-3 py-1.5 rounded-lg transition font-medium ${filter === 'unread' ? 'bg-indigo-600 text-white' : 'text-slate-400'}`}
              >
                Unread ({notifications.filter(n => n.unread).length})
              </button>
            </div>

            <button
              onClick={markAllRead}
              className="px-3.5 py-2 rounded-xl bg-slate-900 hover:bg-slate-800 border border-slate-800 text-xs font-semibold text-slate-300 transition"
            >
              Mark All Read
            </button>
          </div>
        </div>

        {/* Notifications List */}
        <div className="space-y-3">
          {filtered.map((n) => {
            const Icon = n.icon;

            return (
              <div
                key={n.id}
                className={`p-4 rounded-2xl border transition flex items-start justify-between gap-4 ${
                  n.unread
                    ? 'bg-gradient-to-r from-indigo-950/40 to-slate-900 border-indigo-500/30'
                    : 'bg-slate-900/60 border-slate-800'
                }`}
              >
                <div className="flex items-start space-x-3.5">
                  <div className="w-9 h-9 rounded-xl bg-indigo-500/10 border border-indigo-500/20 flex items-center justify-center text-indigo-400 shrink-0 mt-0.5">
                    <Icon className="w-4.5 h-4.5" />
                  </div>

                  <div className="space-y-1">
                    <div className="flex items-center gap-2">
                      <h3 className="text-xs font-bold text-slate-100">{n.title}</h3>
                      {n.unread && (
                        <span className="w-2 h-2 rounded-full bg-indigo-400 animate-pulse" />
                      )}
                    </div>
                    <p className="text-xs text-slate-300 leading-relaxed">{n.message}</p>
                    <div className="flex items-center gap-3 text-[10px] text-slate-500 pt-1 font-mono">
                      <span>{n.category}</span>
                      <span>•</span>
                      <span>{n.time}</span>
                    </div>
                  </div>
                </div>

                <button
                  onClick={() => deleteNotification(n.id)}
                  className="text-slate-500 hover:text-red-400 p-1 transition"
                >
                  <Trash2 className="w-4 h-4" />
                </button>
              </div>
            );
          })}
        </div>
      </main>
    </div>
  );
}

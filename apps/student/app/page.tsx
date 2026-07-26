'use client';

import React from 'react';
import Link from 'next/link';
import { StudentSidebar } from '../components/Sidebar';
import { 
  Sparkles, 
  MessageSquareBot, 
  BookOpen, 
  Calendar, 
  CheckCircle2, 
  Clock, 
  Link2, 
  TrendingUp, 
  ArrowUpRight,
  AlertCircle,
  FileText,
  ChevronRight
} from 'lucide-react';

export default function StudentDashboardPage() {
  const timetable = [
    { time: '09:00 AM - 10:30 AM', subject: 'CS301: Advanced Data Structures', room: 'Hall B2', teacher: 'Dr. Sarah Connor' },
    { time: '11:00 AM - 12:30 PM', subject: 'CS305: Database Systems', room: 'Lab 4', teacher: 'Prof. Alex Mercer' },
    { time: '02:00 PM - 03:30 PM', subject: 'CS310: Artificial Intelligence & RAG', room: 'Auditorium 1', teacher: 'Dr. Alan Turing' },
  ];

  const recentChats = [
    { title: 'CS301 Midterm Exam Syllabus & Allowed Notes', time: '2 hours ago', tokens: '340' },
    { title: 'Issued Library Books Return Date Extension', time: 'Yesterday', tokens: '180' },
    { title: 'Attendance Requirement for Practical Lab 4', time: '3 days ago', tokens: '210' },
  ];

  return (
    <div className="flex min-h-screen bg-slate-950 text-slate-100 font-sans">
      <StudentSidebar />

      <main className="flex-1 p-8 space-y-8 overflow-y-auto">
        {/* Top Greeting Banner */}
        <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-indigo-950/60 via-purple-950/40 to-slate-900 border border-indigo-500/20 shadow-xl">
          <div className="space-y-1">
            <div className="inline-flex items-center space-x-2 text-xs font-semibold text-indigo-400 bg-indigo-500/10 px-2.5 py-1 rounded-full border border-indigo-500/20">
              <Sparkles className="w-3.5 h-3.5 text-indigo-400" />
              <span>CampusAI Active Session • Stanford University</span>
            </div>
            <h1 className="text-2xl font-bold text-white">Welcome Back, Shubham Zende 👋</h1>
            <p className="text-xs text-slate-400">Computer Science & Engineering • Student ID: #STU-2026-9812</p>
          </div>

          <Link
            href="/chat"
            className="self-start md:self-auto px-5 py-3 rounded-xl bg-gradient-to-r from-indigo-600 to-purple-600 hover:from-indigo-500 hover:to-purple-500 text-white font-semibold text-xs shadow-lg shadow-indigo-600/30 transition flex items-center gap-2"
          >
            <MessageSquareBot className="w-4 h-4" /> Ask CampusAI Assistant
          </Link>
        </div>

        {/* Metrics Grid */}
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-5">
          <div className="p-5 rounded-2xl bg-slate-900/60 border border-slate-800 space-y-2">
            <div className="flex items-center justify-between text-xs font-semibold text-slate-400">
              <span>Attendance Rate</span>
              <TrendingUp className="w-4 h-4 text-emerald-400" />
            </div>
            <div className="text-3xl font-extrabold text-emerald-400">92.5%</div>
            <p className="text-[11px] text-slate-500">Above 75% requirement (CS Dept)</p>
          </div>

          <div className="p-5 rounded-2xl bg-slate-900/60 border border-slate-800 space-y-2">
            <div className="flex items-center justify-between text-xs font-semibold text-slate-400">
              <span>Connected Accounts</span>
              <Link2 className="w-4 h-4 text-indigo-400" />
            </div>
            <div className="text-3xl font-extrabold text-indigo-400">3 Connected</div>
            <p className="text-[11px] text-slate-500">ERP, Koha Library, Canvas LMS</p>
          </div>

          <div className="p-5 rounded-2xl bg-slate-900/60 border border-slate-800 space-y-2">
            <div className="flex items-center justify-between text-xs font-semibold text-slate-400">
              <span>Library Books Issued</span>
              <BookOpen className="w-4 h-4 text-amber-400" />
            </div>
            <div className="text-3xl font-extrabold text-amber-400">2 Active</div>
            <p className="text-[11px] text-slate-500">Next return: Nov 17 (3 days)</p>
          </div>

          <div className="p-5 rounded-2xl bg-slate-900/60 border border-slate-800 space-y-2">
            <div className="flex items-center justify-between text-xs font-semibold text-slate-400">
              <span>AI Queries Today</span>
              <Sparkles className="w-4 h-4 text-purple-400" />
            </div>
            <div className="text-3xl font-extrabold text-purple-400">14 / 100</div>
            <p className="text-[11px] text-slate-500">RAG Vector Tokens Available</p>
          </div>
        </div>

        {/* Two Column Layout: Timetable & Recent AI Chats */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {/* Today's Timetable (2 cols) */}
          <div className="lg:col-span-2 space-y-4 p-6 rounded-2xl bg-slate-900/60 border border-slate-800">
            <div className="flex items-center justify-between">
              <h2 className="text-base font-bold flex items-center gap-2">
                <Calendar className="w-4 h-4 text-indigo-400" /> Today's Class Schedule
              </h2>
              <span className="text-xs text-slate-400">Monday, Nov 14</span>
            </div>

            <div className="space-y-3">
              {timetable.map((slot, idx) => (
                <div 
                  key={idx} 
                  className="flex flex-col sm:flex-row sm:items-center justify-between p-4 rounded-xl bg-slate-950/80 border border-slate-800/80 hover:border-slate-700 transition gap-3"
                >
                  <div className="space-y-1">
                    <h3 className="text-xs font-bold text-slate-100">{slot.subject}</h3>
                    <p className="text-[11px] text-slate-400 flex items-center gap-2">
                      <span>{slot.teacher}</span> • <span className="text-indigo-400 font-medium">{slot.room}</span>
                    </p>
                  </div>
                  <div className="px-3 py-1.5 rounded-lg bg-indigo-950/50 border border-indigo-800/40 text-[11px] font-mono text-indigo-300 self-start sm:self-auto flex items-center gap-1.5">
                    <Clock className="w-3 h-3 text-indigo-400" /> {slot.time}
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* Recent AI Conversations (1 col) */}
          <div className="space-y-4 p-6 rounded-2xl bg-slate-900/60 border border-slate-800">
            <div className="flex items-center justify-between">
              <h2 className="text-base font-bold flex items-center gap-2">
                <MessageSquareBot className="w-4 h-4 text-purple-400" /> Recent RAG Chats
              </h2>
              <Link href="/chat" className="text-xs text-purple-400 hover:underline">View All</Link>
            </div>

            <div className="space-y-3">
              {recentChats.map((chat, idx) => (
                <Link
                  key={idx}
                  href="/chat"
                  className="block p-3.5 rounded-xl bg-slate-950/80 border border-slate-800/80 hover:border-purple-500/40 transition space-y-1.5 group"
                >
                  <div className="flex items-center justify-between">
                    <h4 className="text-xs font-semibold text-slate-200 group-hover:text-purple-300 transition line-clamp-1">
                      {chat.title}
                    </h4>
                    <ChevronRight className="w-3.5 h-3.5 text-slate-500 group-hover:text-purple-400" />
                  </div>
                  <div className="flex items-center justify-between text-[10px] text-slate-400 font-mono">
                    <span>{chat.time}</span>
                    <span>{chat.tokens} tokens</span>
                  </div>
                </Link>
              ))}
            </div>
          </div>
        </div>
      </main>
    </div>
  );
}

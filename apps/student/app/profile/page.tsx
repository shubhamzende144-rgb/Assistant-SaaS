'use client';

import React from 'react';
import { StudentSidebar } from '../../components/Sidebar';
import { 
  User, 
  Mail, 
  GraduationCap, 
  Calendar, 
  Building2, 
  ShieldCheck, 
  Clock, 
  KeyRound,
  BookOpen,
  Award,
  CheckCircle2
} from 'lucide-react';

export default function StudentProfilePage() {
  const securityLogs = [
    { event: 'Successful Portal Login', ip: '192.168.1.45', device: 'macOS Chrome 124', time: 'Today, 10:14 AM' },
    { event: 'ChromaDB RAG Query Session', ip: '192.168.1.45', device: 'macOS Chrome 124', time: 'Today, 10:15 AM' },
    { event: 'Koha Library ERP Sync', ip: '192.168.1.45', device: 'API Sync Worker', time: 'Yesterday, 04:30 PM' },
  ];

  return (
    <div className="flex min-h-screen bg-slate-950 text-slate-100 font-sans">
      <StudentSidebar />

      <main className="flex-1 p-8 space-y-8 overflow-y-auto">
        {/* Profile Banner */}
        <div className="p-8 rounded-2xl bg-gradient-to-r from-indigo-950/80 via-purple-950/60 to-slate-900 border border-indigo-500/30 shadow-2xl flex flex-col md:flex-row items-center justify-between gap-6">
          <div className="flex items-center space-x-5">
            <div className="w-20 h-20 rounded-2xl bg-gradient-to-tr from-indigo-500 via-purple-500 to-pink-500 flex items-center justify-center font-extrabold text-2xl text-white shadow-xl shadow-indigo-500/30">
              SZ
            </div>
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <h1 className="text-2xl font-bold text-white">Shubham Zende</h1>
                <span className="px-2.5 py-0.5 rounded-full bg-emerald-500/20 text-emerald-300 text-[10px] font-bold border border-emerald-500/30 flex items-center gap-1">
                  <CheckCircle2 className="w-3 h-3" /> Active Student
                </span>
              </div>
              <p className="text-xs text-slate-300 flex items-center gap-2">
                <GraduationCap className="w-4 h-4 text-indigo-400" /> B.Tech Computer Science & Engineering
              </p>
              <p className="text-[11px] text-slate-400">Stanford University • Student ID: #STU-2026-9812</p>
            </div>
          </div>

          <div className="flex gap-3">
            <button className="px-4 py-2 rounded-xl bg-indigo-600 hover:bg-indigo-500 font-semibold text-xs transition shadow-lg shadow-indigo-600/30">
              Edit Profile
            </button>
          </div>
        </div>

        {/* Academic Details & Security Logs Grid */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {/* Details (2 cols) */}
          <div className="lg:col-span-2 space-y-6">
            <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 space-y-4">
              <h3 className="text-sm font-bold text-slate-100 flex items-center gap-2">
                <User className="w-4 h-4 text-indigo-400" /> Academic & Personal Information
              </h3>

              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 text-xs">
                <div className="p-3.5 rounded-xl bg-slate-950/80 border border-slate-800/80">
                  <span className="text-slate-400 block text-[11px] mb-1">Official Student Email</span>
                  <span className="font-semibold text-slate-100">shubham@stanford.edu</span>
                </div>
                <div className="p-3.5 rounded-xl bg-slate-950/80 border border-slate-800/80">
                  <span className="text-slate-400 block text-[11px] mb-1">Department</span>
                  <span className="font-semibold text-slate-100">Computer Science & AI</span>
                </div>
                <div className="p-3.5 rounded-xl bg-slate-950/80 border border-slate-800/80">
                  <span className="text-slate-400 block text-[11px] mb-1">Current Academic Year</span>
                  <span className="font-semibold text-slate-100">Year 3 (Semester 6)</span>
                </div>
                <div className="p-3.5 rounded-xl bg-slate-950/80 border border-slate-800/80">
                  <span className="text-slate-400 block text-[11px] mb-1">Enrollment Date</span>
                  <span className="font-semibold text-slate-100">August 15, 2023</span>
                </div>
              </div>
            </div>

            {/* Performance Stats */}
            <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 space-y-4">
              <h3 className="text-sm font-bold text-slate-100 flex items-center gap-2">
                <Award className="w-4 h-4 text-purple-400" /> Academic Performance Summary
              </h3>

              <div className="grid grid-cols-3 gap-4 text-center">
                <div className="p-4 rounded-xl bg-slate-950/80 border border-slate-800/80">
                  <span className="text-xs text-slate-400 block">Cumulative GPA</span>
                  <span className="text-2xl font-extrabold text-indigo-400 mt-1 block">3.92 / 4.0</span>
                </div>
                <div className="p-4 rounded-xl bg-slate-950/80 border border-slate-800/80">
                  <span className="text-xs text-slate-400 block">Credits Earned</span>
                  <span className="text-2xl font-extrabold text-emerald-400 mt-1 block">94 Units</span>
                </div>
                <div className="p-4 rounded-xl bg-slate-950/80 border border-slate-800/80">
                  <span className="text-xs text-slate-400 block">Attendance Score</span>
                  <span className="text-2xl font-extrabold text-amber-400 mt-1 block">92.5%</span>
                </div>
              </div>
            </div>
          </div>

          {/* Security Log Sidebar (1 col) */}
          <div className="space-y-4 p-6 rounded-2xl bg-slate-900/60 border border-slate-800">
            <h3 className="text-sm font-bold text-slate-100 flex items-center gap-2">
              <ShieldCheck className="w-4 h-4 text-emerald-400" /> Recent Security Activity
            </h3>

            <div className="space-y-3">
              {securityLogs.map((log, idx) => (
                <div key={idx} className="p-3.5 rounded-xl bg-slate-950/80 border border-slate-800/80 space-y-1">
                  <p className="text-xs font-semibold text-slate-200">{log.event}</p>
                  <p className="text-[10px] text-slate-400 font-mono">{log.ip} • {log.device}</p>
                  <p className="text-[10px] text-indigo-400">{log.time}</p>
                </div>
              ))}
            </div>
          </div>
        </div>
      </main>
    </div>
  );
}

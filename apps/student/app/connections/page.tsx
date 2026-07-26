'use client';

import React, { useState } from 'react';
import { StudentSidebar } from '../../components/Sidebar';
import { 
  Link2, 
  Database, 
  BookOpen, 
  GraduationCap, 
  Mail, 
  HardDrive, 
  CheckCircle2, 
  RefreshCw, 
  AlertCircle,
  ExternalLink,
  ShieldCheck
} from 'lucide-react';

export default function StudentConnectionsPage() {
  const [syncingId, setSyncingId] = useState<string | null>(null);

  const [connectors, setConnectors] = useState([
    {
      id: 'erp',
      name: 'Oracle / Banner ERP System',
      category: 'Attendance & Timetable',
      description: 'Syncs live class attendance, semester grade sheets, and exam hall tickets.',
      icon: Database,
      status: 'Connected',
      lastSynced: '10 minutes ago',
      color: 'emerald'
    },
    {
      id: 'lms',
      name: 'Canvas LMS Portal',
      category: 'Coursework & Assignments',
      description: 'Syncs assignment due dates, lecture notes, and syllabus PDFs to ChromaDB.',
      icon: GraduationCap,
      status: 'Connected',
      lastSynced: '1 hour ago',
      color: 'emerald'
    },
    {
      id: 'library',
      name: 'Koha Library ERP',
      category: 'Issued Books & Catalog',
      description: 'Tracks checked out books, return due dates, and digital research paper access.',
      icon: BookOpen,
      status: 'Connected',
      lastSynced: '3 hours ago',
      color: 'emerald'
    },
    {
      id: 'email',
      name: 'Stanford Outlook Email',
      category: 'Official Communications',
      description: 'Syncs dean announcements and department notices for AI instant search.',
      icon: Mail,
      status: 'Connected',
      lastSynced: 'Yesterday',
      color: 'emerald'
    },
    {
      id: 'gdrive',
      name: 'Google Drive Academic Folder',
      category: 'Personal Documents',
      description: 'Connect personal study notes and lab code for AI RAG citation.',
      icon: HardDrive,
      status: 'Available',
      lastSynced: 'Not connected',
      color: 'slate'
    }
  ]);

  const handleSync = (id: string) => {
    setSyncingId(id);
    setTimeout(() => {
      setSyncingId(null);
      setConnectors(prev => prev.map(c => c.id === id ? { ...c, lastSynced: 'Just now' } : c));
    }, 1000);
  };

  return (
    <div className="flex min-h-screen bg-slate-950 text-slate-100 font-sans">
      <StudentSidebar />

      <main className="flex-1 p-8 space-y-8 overflow-y-auto">
        <div className="space-y-2">
          <div className="inline-flex items-center space-x-2 text-xs font-semibold text-indigo-400 bg-indigo-500/10 px-2.5 py-1 rounded-full border border-indigo-500/20">
            <Link2 className="w-3.5 h-3.5" />
            <span>Secure Connector Hub • 4 Active Connections</span>
          </div>
          <h1 className="text-2xl font-bold">Connected University Accounts</h1>
          <p className="text-xs text-slate-400">CampusAI securely accesses your connected accounts to answer personalized questions.</p>
        </div>

        {/* Connectors Grid */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          {connectors.map((c) => {
            const Icon = c.icon;
            const isSyncing = syncingId === c.id;

            return (
              <div 
                key={c.id}
                className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 space-y-4 hover:border-slate-700 transition flex flex-col justify-between"
              >
                <div className="space-y-3">
                  <div className="flex items-center justify-between">
                    <div className="w-10 h-10 rounded-xl bg-indigo-500/10 border border-indigo-500/20 flex items-center justify-center text-indigo-400">
                      <Icon className="w-5 h-5" />
                    </div>
                    {c.status === 'Connected' ? (
                      <span className="px-2.5 py-1 rounded-full bg-emerald-500/10 text-emerald-400 text-[10px] font-bold border border-emerald-500/20 flex items-center gap-1">
                        <CheckCircle2 className="w-3 h-3" /> Connected
                      </span>
                    ) : (
                      <span className="px-2.5 py-1 rounded-full bg-slate-800 text-slate-400 text-[10px] font-bold">
                        Not Connected
                      </span>
                    )}
                  </div>

                  <div>
                    <h3 className="text-base font-bold text-slate-100">{c.name}</h3>
                    <p className="text-[11px] text-indigo-400 font-medium">{c.category}</p>
                  </div>

                  <p className="text-xs text-slate-400 leading-relaxed">{c.description}</p>
                </div>

                <div className="pt-4 border-t border-slate-800/80 flex items-center justify-between text-xs">
                  <span className="text-[10px] text-slate-500 font-mono">Last synced: {c.lastSynced}</span>
                  <button
                    onClick={() => handleSync(c.id)}
                    disabled={isSyncing}
                    className="px-3.5 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 font-semibold text-xs transition flex items-center gap-1.5 disabled:opacity-50"
                  >
                    <RefreshCw className={`w-3.5 h-3.5 text-indigo-400 ${isSyncing ? 'animate-spin' : ''}`} />
                    {isSyncing ? 'Syncing...' : 'Sync Now'}
                  </button>
                </div>
              </div>
            );
          })}
        </div>
      </main>
    </div>
  );
}

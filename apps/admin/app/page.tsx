'use client';

import React, { useState } from 'react';
import { 
  Building2, 
  Users, 
  FileText, 
  Database, 
  CheckCircle2, 
  UploadCloud, 
  RefreshCw, 
  Activity, 
  Search, 
  BarChart3, 
  ShieldCheck,
  TrendingUp,
  Cpu,
  Trash2
} from 'lucide-react';

export default function CollegeAdminDashboardPage() {
  const [documents, setDocuments] = useState([
    { id: '1', name: 'CS301_Syllabus_2026.pdf', size: '2.4 MB', chunks: 42, status: 'Indexed', uploadedBy: 'Admin (Academic Dept)', date: 'Nov 12, 2026' },
    { id: '2', name: 'Stanford_Academic_Calendar_2026.pdf', size: '1.8 MB', chunks: 28, status: 'Indexed', uploadedBy: 'Admin (Registrar)', date: 'Nov 10, 2026' },
    { id: '3', name: 'Library_Loan_Rules_2026.pdf', size: '940 KB', chunks: 14, status: 'Indexed', uploadedBy: 'Admin (Library)', date: 'Nov 08, 2026' },
    { id: '4', name: 'Campus_Hostel_Guidelines.pdf', size: '3.1 MB', chunks: 56, status: 'Indexed', uploadedBy: 'Admin (Student Affairs)', date: 'Nov 05, 2026' }
  ]);

  const [isUploading, setIsUploading] = useState(false);

  const handleUpload = () => {
    setIsUploading(true);
    setTimeout(() => {
      setIsUploading(false);
      setDocuments(prev => [
        { id: Date.now().toString(), name: 'CS310_AI_RAG_Lab_Manual.pdf', size: '4.2 MB', chunks: 64, status: 'Indexed', uploadedBy: 'Admin (Academic Dept)', date: 'Just now' },
        ...prev
      ]);
    }, 1200);
  };

  const deleteDoc = (id: string) => {
    setDocuments(prev => prev.filter(d => d.id !== id));
  };

  return (
    <div className="min-h-screen bg-slate-950 text-slate-100 font-sans p-8 space-y-8">
      {/* Top Admin Header */}
      <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-purple-950/80 via-indigo-950/60 to-slate-900 border border-purple-500/30 shadow-2xl">
        <div className="space-y-1">
          <div className="inline-flex items-center space-x-2 text-xs font-semibold text-purple-400 bg-purple-500/10 px-2.5 py-1 rounded-full border border-purple-500/20">
            <Building2 className="w-3.5 h-3.5" />
            <span>Stanford University • College Admin Panel</span>
          </div>
          <h1 className="text-2xl font-bold">Institutional Knowledge & RAG Control</h1>
          <p className="text-xs text-slate-400">Manage student access, vector collections, ERP connectors, and document indexing.</p>
        </div>

        <div className="flex items-center gap-3">
          <button 
            onClick={handleUpload}
            disabled={isUploading}
            className="px-5 py-2.5 rounded-xl bg-purple-600 hover:bg-purple-500 text-white text-xs font-semibold shadow-lg shadow-purple-600/30 transition flex items-center gap-2 disabled:opacity-50"
          >
            <UploadCloud className="w-4 h-4" /> {isUploading ? 'Indexing Document...' : 'Upload Knowledge PDF'}
          </button>
        </div>
      </div>

      {/* Metrics Row */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-5">
        <div className="p-5 rounded-2xl bg-slate-900/60 border border-slate-800 space-y-2">
          <div className="flex items-center justify-between text-xs font-semibold text-slate-400">
            <span>Enrolled Students</span>
            <Users className="w-4 h-4 text-indigo-400" />
          </div>
          <div className="text-3xl font-extrabold text-indigo-400">4,250</div>
          <p className="text-[11px] text-slate-500">Active Multi-Tenant Accounts</p>
        </div>

        <div className="p-5 rounded-2xl bg-slate-900/60 border border-slate-800 space-y-2">
          <div className="flex items-center justify-between text-xs font-semibold text-slate-400">
            <span>Indexed Documents</span>
            <FileText className="w-4 h-4 text-purple-400" />
          </div>
          <div className="text-3xl font-extrabold text-purple-400">1,320</div>
          <p className="text-[11px] text-slate-500">Syllabi, Policies, Timetables</p>
        </div>

        <div className="p-5 rounded-2xl bg-slate-900/60 border border-slate-800 space-y-2">
          <div className="flex items-center justify-between text-xs font-semibold text-slate-400">
            <span>ChromaDB Vectors</span>
            <Database className="w-4 h-4 text-emerald-400" />
          </div>
          <div className="text-3xl font-extrabold text-emerald-400">48,920</div>
          <p className="text-[11px] text-slate-500">Collection: col_stanford_01</p>
        </div>

        <div className="p-5 rounded-2xl bg-slate-900/60 border border-slate-800 space-y-2">
          <div className="flex items-center justify-between text-xs font-semibold text-slate-400">
            <span>RAG Query Accuracy</span>
            <Activity className="w-4 h-4 text-amber-400" />
          </div>
          <div className="text-3xl font-extrabold text-amber-400">99.4%</div>
          <p className="text-[11px] text-slate-500">Sub-second Latency (142ms)</p>
        </div>
      </div>

      {/* Main Content: Connector Health & Knowledge Base Table */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        {/* Document Knowledge Base Table (2 cols) */}
        <div className="lg:col-span-2 p-6 rounded-2xl bg-slate-900/60 border border-slate-800 space-y-4">
          <div className="flex items-center justify-between">
            <h2 className="text-base font-bold flex items-center gap-2">
              <FileText className="w-4 h-4 text-purple-400" /> Knowledge Base Documents
            </h2>
            <span className="text-xs text-slate-400">{documents.length} Files Total</span>
          </div>

          <div className="overflow-x-auto">
            <table className="w-full text-left text-xs border-collapse">
              <thead>
                <tr className="border-b border-slate-800 text-slate-400 text-[11px] uppercase tracking-wider">
                  <th className="py-3 px-2 font-semibold">Document Title</th>
                  <th className="py-3 px-2 font-semibold">Size</th>
                  <th className="py-3 px-2 font-semibold">Chunks</th>
                  <th className="py-3 px-2 font-semibold">Status</th>
                  <th className="py-3 px-2 font-semibold text-right">Actions</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-800/80">
                {documents.map((doc) => (
                  <tr key={doc.id} className="hover:bg-slate-950/40 transition">
                    <td className="py-3.5 px-2 font-medium text-slate-200">
                      {doc.name}
                      <span className="block text-[10px] text-slate-500">{doc.uploadedBy} • {doc.date}</span>
                    </td>
                    <td className="py-3.5 px-2 text-slate-400 font-mono">{doc.size}</td>
                    <td className="py-3.5 px-2 text-slate-400 font-mono">{doc.chunks} vector chunks</td>
                    <td className="py-3.5 px-2">
                      <span className="px-2 py-0.5 rounded-full bg-emerald-500/10 text-emerald-400 text-[10px] font-bold border border-emerald-500/20">
                        {doc.status}
                      </span>
                    </td>
                    <td className="py-3.5 px-2 text-right">
                      <button 
                        onClick={() => deleteDoc(doc.id)}
                        className="text-slate-500 hover:text-red-400 p-1 transition"
                      >
                        <Trash2 className="w-4 h-4" />
                      </button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>

        {/* Live Connectors Status (1 col) */}
        <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 space-y-4">
          <h2 className="text-base font-bold flex items-center gap-2">
            <Cpu className="w-4 h-4 text-emerald-400" /> Live Connector Health
          </h2>

          <div className="space-y-3 text-xs">
            <div className="p-3.5 rounded-xl bg-slate-950/80 border border-slate-800/80 flex items-center justify-between">
              <div>
                <p className="font-semibold text-slate-200">Oracle / Banner ERP</p>
                <p className="text-[10px] text-slate-400">Attendance & Marks Sync</p>
              </div>
              <span className="px-2 py-0.5 rounded-full bg-emerald-500/10 text-emerald-400 text-[10px] font-bold">Healthy</span>
            </div>

            <div className="p-3.5 rounded-xl bg-slate-950/80 border border-slate-800/80 flex items-center justify-between">
              <div>
                <p className="font-semibold text-slate-200">Canvas LMS Connector</p>
                <p className="text-[10px] text-slate-400">Syllabus PDF Crawler</p>
              </div>
              <span className="px-2 py-0.5 rounded-full bg-emerald-500/10 text-emerald-400 text-[10px] font-bold">Healthy</span>
            </div>

            <div className="p-3.5 rounded-xl bg-slate-950/80 border border-slate-800/80 flex items-center justify-between">
              <div>
                <p className="font-semibold text-slate-200">Koha Library ERP</p>
                <p className="text-[10px] text-slate-400">Issued Books Catalog</p>
              </div>
              <span className="px-2 py-0.5 rounded-full bg-emerald-500/10 text-emerald-400 text-[10px] font-bold">Healthy</span>
            </div>

            <div className="p-3.5 rounded-xl bg-slate-950/80 border border-slate-800/80 flex items-center justify-between">
              <div>
                <p className="font-semibold text-slate-200">Website Crawler Service</p>
                <p className="text-[10px] text-slate-400">142 Pages Crawled</p>
              </div>
              <span className="px-2 py-0.5 rounded-full bg-indigo-500/10 text-indigo-400 text-[10px] font-bold">Active</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

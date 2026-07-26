'use client';

import React, { useState } from 'react';
import { 
  Sparkles, 
  Bot, 
  Zap, 
  ShieldCheck, 
  FileText, 
  ArrowRight, 
  CheckCircle2, 
  GraduationCap, 
  Database, 
  Search, 
  Layers, 
  Cpu,
  ChevronRight,
  UserCheck
} from 'lucide-react';

export default function LandingPage() {
  const [activeTab, setActiveTab] = useState<'rag' | 'erp' | 'security'>('rag');
  const [searchPrompt, setSearchPrompt] = useState('What are the CS301 midterm exam policies and library book return rules?');
  const [isSearching, setIsSearching] = useState(false);
  const [searchResult, setSearchResult] = useState<string | null>(null);

  const handleDemoSearch = (e: React.FormEvent) => {
    e.preventDefault();
    setIsSearching(true);
    setTimeout(() => {
      setSearchResult(
        "Based on Stanford CS301 syllabus (Doc #284) & Library ERP:\n1. Midterm Exam: Nov 14, 10:00 AM in Room 102. Allowed: 1 sheet of handwritten notes.\n2. Issued Library Books: 'Database Systems' due in 3 days (Nov 17)."
      );
      setIsSearching(false);
    }, 800);
  };

  return (
    <div className="min-h-screen bg-slate-950 text-slate-100 selection:bg-indigo-500 selection:text-white font-sans">
      {/* 1. Header & Navigation Bar */}
      <header className="sticky top-0 z-50 backdrop-blur-md bg-slate-950/80 border-b border-slate-800/80">
        <div className="max-w-7xl mx-auto px-6 h-16 flex items-center justify-between">
          <div className="flex items-center space-x-3">
            <div className="h-9 w-9 rounded-xl bg-gradient-to-tr from-indigo-500 via-purple-500 to-pink-500 flex items-center justify-center shadow-lg shadow-indigo-500/25">
              <GraduationCap className="h-5 w-5 text-white" />
            </div>
            <span className="font-bold text-lg bg-gradient-to-r from-white via-slate-200 to-indigo-300 bg-clip-text text-transparent">
              CampusAI
            </span>
          </div>

          <nav className="hidden md:flex items-center space-x-8 text-xs font-medium text-slate-400">
            <a href="#features" className="hover:text-slate-100 transition">Features</a>
            <a href="#demo" className="hover:text-slate-100 transition">Live Demo</a>
            <a href="#pricing" className="hover:text-slate-100 transition">Pricing</a>
            <a href="#security" className="hover:text-slate-100 transition">Enterprise Security</a>
          </nav>

          <div className="flex items-center space-x-4">
            <a 
              href="http://localhost:3000/login" 
              className="text-xs font-semibold text-slate-300 hover:text-white transition px-3 py-2"
            >
              Sign In
            </a>
            <a 
              href="http://localhost:3000" 
              className="text-xs font-semibold px-4 py-2 rounded-lg bg-gradient-to-r from-indigo-600 to-purple-600 hover:from-indigo-500 hover:to-purple-500 text-white shadow-lg shadow-indigo-600/30 transition flex items-center gap-1.5"
            >
              Launch Student Portal <ArrowRight className="w-3.5 h-3.5" />
            </a>
          </div>
        </div>
      </header>

      {/* 2. Hero Section */}
      <section className="relative pt-20 pb-16 px-6 overflow-hidden">
        <div className="absolute top-0 left-1/2 -translate-x-1/2 w-[800px] h-[350px] bg-gradient-to-b from-indigo-600/20 via-purple-600/10 to-transparent blur-3xl rounded-full pointer-events-none" />
        
        <div className="max-w-5xl mx-auto text-center space-y-8 relative z-10">
          <div className="inline-flex items-center space-x-2 px-3.5 py-1.5 rounded-full bg-indigo-950/60 border border-indigo-500/30 text-indigo-300 text-xs font-semibold shadow-inner">
            <Sparkles className="w-3.5 h-3.5 text-indigo-400" />
            <span>Introducing CampusAI 2.0 Multi-Tenant RAG SaaS</span>
          </div>

          <h1 className="text-4xl md:text-6xl font-extrabold tracking-tight leading-tight">
            Your University Knowledge Base, <br />
            <span className="bg-gradient-to-r from-indigo-400 via-purple-300 to-pink-400 bg-clip-text text-transparent">
              Supercharged by AI & RAG
            </span>
          </h1>

          <p className="max-w-2xl mx-auto text-slate-400 text-base md:text-lg leading-relaxed">
            Provide every college with its own dedicated AI assistant. Answering student questions with sub-second accuracy from connected ERP, LMS, library systems, and campus documents.
          </p>

          <div className="flex flex-col sm:flex-row items-center justify-center gap-4 pt-2">
            <a 
              href="http://localhost:3000" 
              className="w-full sm:w-auto px-6 py-3.5 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white font-semibold text-sm shadow-xl shadow-indigo-600/30 transition flex items-center justify-center gap-2"
            >
              Explore Student Assistant <ArrowRight className="w-4 h-4" />
            </a>
            <a 
              href="http://localhost:3001" 
              className="w-full sm:w-auto px-6 py-3.5 rounded-xl bg-slate-900 hover:bg-slate-800 border border-slate-800 text-slate-200 font-semibold text-sm transition flex items-center justify-center gap-2"
            >
              <Cpu className="w-4 h-4 text-purple-400" /> College Admin Control Panel
            </a>
          </div>
        </div>

        {/* Live Search Preview Widget */}
        <div id="demo" className="max-w-4xl mx-auto mt-16 rounded-2xl border border-slate-800 bg-slate-900/80 p-6 shadow-2xl backdrop-blur-xl relative">
          <div className="flex items-center justify-between pb-4 border-b border-slate-800/80 text-xs font-semibold text-slate-400">
            <div className="flex items-center space-x-2">
              <div className="w-3 h-3 rounded-full bg-red-500/80" />
              <div className="w-3 h-3 rounded-full bg-yellow-500/80" />
              <div className="w-3 h-3 rounded-full bg-green-500/80" />
              <span className="ml-2 text-slate-300 font-mono">campus-ai-rag-preview.internal</span>
            </div>
            <span className="text-emerald-400 flex items-center gap-1">
              <span className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse" /> ChromaDB Connected
            </span>
          </div>

          <form onSubmit={handleDemoSearch} className="mt-4 flex gap-2">
            <div className="relative flex-1">
              <Search className="w-4 h-4 absolute left-3.5 top-3.5 text-slate-500" />
              <input
                type="text"
                value={searchPrompt}
                onChange={(e) => setSearchPrompt(e.target.value)}
                placeholder="Ask anything about campus policies, grades, library books..."
                className="w-full pl-10 pr-4 py-2.5 rounded-xl border border-slate-800 bg-slate-950 text-slate-100 text-xs placeholder-slate-500 focus:outline-none focus:ring-2 focus:ring-indigo-500"
              />
            </div>
            <button
              type="submit"
              disabled={isSearching}
              className="px-5 py-2.5 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-semibold transition disabled:opacity-50"
            >
              {isSearching ? 'Searching RAG...' : 'Ask AI'}
            </button>
          </form>

          {searchResult && (
            <div className="mt-4 p-4 rounded-xl bg-slate-950/90 border border-indigo-900/40 text-xs text-slate-300 font-mono whitespace-pre-line leading-relaxed space-y-2 animate-in fade-in">
              <p>{searchResult}</p>
              <div className="pt-2 border-t border-slate-800 flex gap-4 text-[11px] text-indigo-400">
                <span>Citation: CS301_Syllabus.pdf</span>
                <span>Latency: 142ms</span>
                <span>Vector Similarity: 0.94</span>
              </div>
            </div>
          )}
        </div>
      </section>

      {/* 3. Trusted Universities Ticker */}
      <section className="py-10 border-y border-slate-900 bg-slate-950/60">
        <div className="max-w-7xl mx-auto px-6 text-center space-y-4">
          <p className="text-xs font-semibold uppercase tracking-widest text-slate-500">
            Trusted by modern academic institutions nationwide
          </p>
          <div className="flex flex-wrap items-center justify-center gap-8 md:gap-16 opacity-60 grayscale hover:grayscale-0 transition text-sm font-semibold text-slate-300">
            <span>Stanford University</span>
            <span>MIT Institute</span>
            <span>Harvard College</span>
            <span>Oxford Academy</span>
            <span>Cambridge Tech</span>
          </div>
        </div>
      </section>

      {/* 4. Features Section */}
      <section id="features" className="py-20 px-6 max-w-7xl mx-auto space-y-16">
        <div className="text-center space-y-4 max-w-2xl mx-auto">
          <h2 className="text-3xl font-bold">Built for Scale, Security, and Speed</h2>
          <p className="text-slate-400 text-sm">
            Everything your college needs to deploy a self-hosted or SaaS AI Assistant with isolated multi-tenant architecture.
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 space-y-4 hover:border-indigo-500/40 transition">
            <div className="w-10 h-10 rounded-xl bg-indigo-500/10 border border-indigo-500/20 flex items-center justify-center text-indigo-400">
              <Database className="w-5 h-5" />
            </div>
            <h3 className="text-lg font-bold">Isolated ChromaDB Vectors</h3>
            <p className="text-xs text-slate-400 leading-relaxed">
              Every college tenant gets isolated vector collections. Document chunks, syllabi, and transcripts are never mixed.
            </p>
          </div>

          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 space-y-4 hover:border-purple-500/40 transition">
            <div className="w-10 h-10 rounded-xl bg-purple-500/10 border border-purple-500/20 flex items-center justify-center text-purple-400">
              <Zap className="w-5 h-5" />
            </div>
            <h3 className="text-lg font-bold">Live ERP & LMS Connectors</h3>
            <p className="text-xs text-slate-400 leading-relaxed">
              Seamlessly sync student attendance, timetable, exam schedules, and library accounts in real time.
            </p>
          </div>

          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 space-y-4 hover:border-pink-500/40 transition">
            <div className="w-10 h-10 rounded-xl bg-pink-500/10 border border-pink-500/20 flex items-center justify-center text-pink-400">
              <ShieldCheck className="w-5 h-5" />
            </div>
            <h3 className="text-lg font-bold">FERPA & HIPAA Compliant</h3>
            <p className="text-xs text-slate-400 leading-relaxed">
              Production-ready RBAC security. Role permissions ensure students only access their own connected records.
            </p>
          </div>
        </div>
      </section>

      {/* 5. Pricing Section */}
      <section id="pricing" className="py-20 px-6 max-w-7xl mx-auto space-y-12">
        <div className="text-center space-y-4 max-w-2xl mx-auto">
          <h2 className="text-3xl font-bold">Simple Institutional SaaS Pricing</h2>
          <p className="text-slate-400 text-sm">Flexible tiering for colleges of all sizes.</p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
          <div className="p-8 rounded-2xl bg-slate-900/60 border border-slate-800 space-y-6">
            <h3 className="text-lg font-bold">Starter Campus</h3>
            <div className="text-3xl font-extrabold">$499 <span className="text-xs text-slate-400 font-normal">/ month</span></div>
            <ul className="space-y-3 text-xs text-slate-300">
              <li className="flex items-center gap-2"><CheckCircle2 className="w-4 h-4 text-emerald-400" /> Up to 1,000 Students</li>
              <li className="flex items-center gap-2"><CheckCircle2 className="w-4 h-4 text-emerald-400" /> 10,000 RAG Vector Chunks</li>
              <li className="flex items-center gap-2"><CheckCircle2 className="w-4 h-4 text-emerald-400" /> Standard ERP Sync</li>
            </ul>
            <button className="w-full py-2.5 rounded-xl bg-slate-800 hover:bg-slate-700 font-semibold text-xs transition">Choose Plan</button>
          </div>

          <div className="p-8 rounded-2xl bg-gradient-to-b from-indigo-950/80 to-slate-900 border border-indigo-500/50 space-y-6 relative shadow-2xl">
            <div className="absolute -top-3 right-6 px-3 py-1 rounded-full bg-indigo-600 text-white text-[10px] font-bold uppercase tracking-wider">Most Popular</div>
            <h3 className="text-lg font-bold">Professional College</h3>
            <div className="text-3xl font-extrabold">$1,299 <span className="text-xs text-slate-400 font-normal">/ month</span></div>
            <ul className="space-y-3 text-xs text-slate-300">
              <li className="flex items-center gap-2"><CheckCircle2 className="w-4 h-4 text-emerald-400" /> Up to 10,000 Students</li>
              <li className="flex items-center gap-2"><CheckCircle2 className="w-4 h-4 text-emerald-400" /> 100,000 RAG Vector Chunks</li>
              <li className="flex items-center gap-2"><CheckCircle2 className="w-4 h-4 text-emerald-400" /> Real-time LMS & ERP Connectors</li>
            </ul>
            <button className="w-full py-2.5 rounded-xl bg-indigo-600 hover:bg-indigo-500 font-semibold text-xs shadow-lg shadow-indigo-600/30 transition">Start Free Trial</button>
          </div>

          <div className="p-8 rounded-2xl bg-slate-900/60 border border-slate-800 space-y-6">
            <h3 className="text-lg font-bold">Enterprise University</h3>
            <div className="text-3xl font-extrabold">Custom</div>
            <ul className="space-y-3 text-xs text-slate-300">
              <li className="flex items-center gap-2"><CheckCircle2 className="w-4 h-4 text-emerald-400" /> Unlimited Students</li>
              <li className="flex items-center gap-2"><CheckCircle2 className="w-4 h-4 text-emerald-400" /> On-Premise / Hybrid Vector DB</li>
              <li className="flex items-center gap-2"><CheckCircle2 className="w-4 h-4 text-emerald-400" /> 24/7 Dedicated SLA Support</li>
            </ul>
            <button className="w-full py-2.5 rounded-xl bg-slate-800 hover:bg-slate-700 font-semibold text-xs transition">Contact Sales</button>
          </div>
        </div>
      </section>

      {/* 6. Footer */}
      <footer className="border-t border-slate-900 bg-slate-950 py-12 px-6">
        <div className="max-w-7xl mx-auto flex flex-col md:flex-row items-center justify-between gap-6 text-xs text-slate-500">
          <div className="flex items-center space-x-2">
            <GraduationCap className="w-4 h-4 text-indigo-400" />
            <span className="font-bold text-slate-300">CampusAI SaaS Platform</span>
          </div>
          <p>© 2026 CampusAI Inc. All rights reserved.</p>
        </div>
      </footer>
    </div>
  );
}

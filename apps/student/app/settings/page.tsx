'use client';

import React, { useState } from 'react';
import { StudentSidebar } from '../../components/Sidebar';
import { 
  Settings, 
  Sparkles, 
  Moon, 
  ShieldCheck, 
  Database, 
  Save,
  CheckCircle2
} from 'lucide-react';

export default function StudentSettingsPage() {
  const [model, setModel] = useState('gpt-4o-mini');
  const [temperature, setTemperature] = useState('0.2');
  const [citations, setCitations] = useState('detailed');
  const [theme, setTheme] = useState('dark');
  const [saved, setSaved] = useState(false);

  const handleSave = (e: React.FormEvent) => {
    e.preventDefault();
    setSaved(true);
    setTimeout(() => setSaved(false), 2000);
  };

  return (
    <div className="flex min-h-screen bg-slate-950 text-slate-100 font-sans">
      <StudentSidebar />

      <main className="flex-1 p-8 space-y-8 overflow-y-auto max-w-4xl">
        <div className="space-y-1">
          <h1 className="text-2xl font-bold flex items-center gap-2">
            <Settings className="w-5 h-5 text-indigo-400" /> Assistant & Portal Settings
          </h1>
          <p className="text-xs text-slate-400">Configure your CampusAI model preferences, citations, and theme.</p>
        </div>

        <form onSubmit={handleSave} className="space-y-6">
          {/* AI Model Preferences */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 space-y-4">
            <h3 className="text-sm font-bold text-slate-100 flex items-center gap-2">
              <Sparkles className="w-4 h-4 text-indigo-400" /> RAG & AI Model Configuration
            </h3>

            <div className="space-y-4 text-xs">
              <div>
                <label className="block font-medium text-slate-300 mb-1">Preferred AI Model Engine</label>
                <select
                  value={model}
                  onChange={(e) => setModel(e.target.value)}
                  className="w-full rounded-xl border border-slate-800 bg-slate-950 px-3.5 py-2.5 text-slate-100 focus:outline-none focus:ring-2 focus:ring-indigo-500"
                >
                  <option value="gpt-4o-mini">OpenAI GPT-4o Mini (Fast Academic Retrieval)</option>
                  <option value="gpt-4o">OpenAI GPT-4o (Deep Reasoning & Syllabus Breakdown)</option>
                  <option value="claude-3-5-sonnet">Anthropic Claude 3.5 Sonnet (Advanced Code & Research)</option>
                </select>
              </div>

              <div>
                <label className="block font-medium text-slate-300 mb-1">RAG Retrieval Temperature (Creativity vs Accuracy)</label>
                <select
                  value={temperature}
                  onChange={(e) => setTemperature(e.target.value)}
                  className="w-full rounded-xl border border-slate-800 bg-slate-950 px-3.5 py-2.5 text-slate-100 focus:outline-none focus:ring-2 focus:ring-indigo-500"
                >
                  <option value="0.0">0.0 — Strict Fact Retrieval (Recommended for Exams)</option>
                  <option value="0.2">0.2 — Balanced Academic Assistance (Default)</option>
                  <option value="0.7">0.7 — Creative Summarization</option>
                </select>
              </div>

              <div>
                <label className="block font-medium text-slate-300 mb-1">Source Citation Detail Level</label>
                <select
                  value={citations}
                  onChange={(e) => setCitations(e.target.value)}
                  className="w-full rounded-xl border border-slate-800 bg-slate-950 px-3.5 py-2.5 text-slate-100 focus:outline-none focus:ring-2 focus:ring-indigo-500"
                >
                  <option value="detailed">Detailed — Document Name, Page Number & Similarity Score</option>
                  <option value="compact">Compact — Document Name Only</option>
                </select>
              </div>
            </div>
          </div>

          {/* Appearance & Interface */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 space-y-4">
            <h3 className="text-sm font-bold text-slate-100 flex items-center gap-2">
              <Moon className="w-4 h-4 text-purple-400" /> Interface Appearance
            </h3>

            <div className="space-y-4 text-xs">
              <div>
                <label className="block font-medium text-slate-300 mb-1">Color Theme Mode</label>
                <select
                  value={theme}
                  onChange={(e) => setTheme(e.target.value)}
                  className="w-full rounded-xl border border-slate-800 bg-slate-950 px-3.5 py-2.5 text-slate-100 focus:outline-none focus:ring-2 focus:ring-indigo-500"
                >
                  <option value="dark">Dark Mode (SaaS Glassmorphism)</option>
                  <option value="system">Follow System Settings</option>
                </select>
              </div>
            </div>
          </div>

          {/* Action Footer */}
          <div className="flex items-center justify-between pt-2">
            {saved && (
              <span className="text-xs text-emerald-400 font-semibold flex items-center gap-1.5 animate-in fade-in">
                <CheckCircle2 className="w-4 h-4" /> Preferences saved successfully!
              </span>
            )}
            {!saved && <div />}

            <button
              type="submit"
              className="px-6 py-2.5 rounded-xl bg-indigo-600 hover:bg-indigo-500 font-semibold text-xs text-white shadow-lg shadow-indigo-600/30 transition flex items-center gap-2"
            >
              <Save className="w-4 h-4" /> Save Preferences
            </button>
          </div>
        </form>
      </main>
    </div>
  );
}

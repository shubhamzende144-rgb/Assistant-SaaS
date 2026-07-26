'use client';

import React, { useState } from 'react';
import { StudentSidebar } from '../../components/Sidebar';
import { 
  Send, 
  Sparkles, 
  Bot, 
  User, 
  FileText, 
  Database, 
  BookOpen, 
  Link2, 
  Globe, 
  Copy, 
  Check, 
  ThumbsUp, 
  ThumbsDown,
  RefreshCw,
  PlusCircle,
  ExternalLink,
  ChevronDown
} from 'lucide-react';

interface ChatMessage {
  id: string;
  sender: 'user' | 'assistant';
  text: string;
  timestamp: string;
  citations?: { title: string; source: string; page?: number }[];
  mode?: string;
}

export default function StudentAIChatPage() {
  const [messages, setMessages] = useState<ChatMessage[]>([
    {
      id: '1',
      sender: 'user',
      text: 'What are the required topics for CS301 Midterm Exam and do I have any library books due soon?',
      timestamp: '10:14 AM'
    },
    {
      id: '2',
      sender: 'assistant',
      text: "Here is the information fetched from your Stanford University RAG Knowledge Base and connected Koha Library ERP:\n\n### 1. CS301 Midterm Exam Topics\nAccording to the official **CS301_Syllabus_2026.pdf** (Section 3):\n- Red-Black Trees & B-Tree indexing\n- Graph Algorithms (Dijkstra, A* Search, Minimum Spanning Trees)\n- Dynamic Programming & Greedy Approaches\n- Allowed in Exam: One A4 handwritten cheat sheet.\n\n### 2. Issued Library Books Status\nYou currently have **2 active books** checked out from Stanford Main Library:\n- **'Database System Concepts (7th Ed)'** — Due: Nov 17, 2026 (3 days remaining)\n- **'Introduction to Algorithms (CLRS)'** — Due: Dec 01, 2026",
      timestamp: '10:14 AM',
      mode: 'Academic RAG + ERP',
      citations: [
        { title: 'CS301_Syllabus_2026.pdf', source: 'Campus Knowledge Base', page: 4 },
        { title: 'Koha Library ERP Integration', source: 'Connected Account' }
      ]
    }
  ]);

  const [input, setInput] = useState('');
  const [selectedMode, setSelectedMode] = useState<'academic' | 'erp' | 'library' | 'web'>('academic');
  const [copiedId, setCopiedId] = useState<string | null>(null);

  const handleSend = (textToSend?: string) => {
    const query = textToSend || input;
    if (!query.trim()) return;

    const userMsg: ChatMessage = {
      id: Date.now().toString(),
      sender: 'user',
      text: query,
      timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
    };

    setMessages(prev => [...prev, userMsg]);
    setInput('');

    // Simulate AI Stream Response
    setTimeout(() => {
      const aiMsg: ChatMessage = {
        id: (Date.now() + 1).toString(),
        sender: 'assistant',
        text: `Based on your request "${query}" scoped to Stanford University (${selectedMode.toUpperCase()} mode):\n\nYour attendance rate for CS301 is currently **92.5%** (12/13 lectures attended). You are well above the 75% department requirement.`,
        timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
        mode: selectedMode,
        citations: [
          { title: 'Stanford ERP Attendance Service', source: 'Oracle ERP Connector' }
        ]
      };
      setMessages(prev => [...prev, aiMsg]);
    }, 600);
  };

  const copyToClipboard = (text: string, id: string) => {
    navigator.clipboard.writeText(text);
    setCopiedId(id);
    setTimeout(() => setCopiedId(null), 2000);
  };

  return (
    <div className="flex h-screen bg-slate-950 text-slate-100 font-sans overflow-hidden">
      <StudentSidebar />

      {/* Main Chat Container */}
      <main className="flex-1 flex flex-col justify-between h-full bg-slate-950 relative">
        {/* Top Header */}
        <header className="px-6 py-4 border-b border-slate-800/80 bg-slate-950/80 backdrop-blur-md flex items-center justify-between z-10">
          <div className="flex items-center space-x-3">
            <div className="w-8 h-8 rounded-xl bg-purple-600/20 border border-purple-500/30 flex items-center justify-center text-purple-400">
              <Bot className="w-4 h-4" />
            </div>
            <div>
              <h1 className="text-sm font-bold text-slate-100 flex items-center gap-2">
                CampusAI RAG Assistant <span className="text-[10px] px-2 py-0.5 rounded-full bg-purple-500/20 text-purple-300 border border-purple-500/30 font-mono">ChromaDB Active</span>
              </h1>
              <p className="text-[11px] text-slate-400">Multi-tenant institutional query engine</p>
            </div>
          </div>

          {/* Mode Selector Tabs */}
          <div className="flex items-center gap-1.5 p-1 rounded-xl bg-slate-900 border border-slate-800 text-xs">
            <button
              onClick={() => setSelectedMode('academic')}
              className={`px-3 py-1.5 rounded-lg transition font-medium flex items-center gap-1.5 ${
                selectedMode === 'academic' ? 'bg-indigo-600 text-white shadow-md' : 'text-slate-400 hover:text-white'
              }`}
            >
              <FileText className="w-3.5 h-3.5" /> Academic RAG
            </button>
            <button
              onClick={() => setSelectedMode('erp')}
              className={`px-3 py-1.5 rounded-lg transition font-medium flex items-center gap-1.5 ${
                selectedMode === 'erp' ? 'bg-indigo-600 text-white shadow-md' : 'text-slate-400 hover:text-white'
              }`}
            >
              <Database className="w-3.5 h-3.5" /> ERP & Grades
            </button>
            <button
              onClick={() => setSelectedMode('library')}
              className={`px-3 py-1.5 rounded-lg transition font-medium flex items-center gap-1.5 ${
                selectedMode === 'library' ? 'bg-indigo-600 text-white shadow-md' : 'text-slate-400 hover:text-white'
              }`}
            >
              <BookOpen className="w-3.5 h-3.5" /> Library
            </button>
          </div>
        </header>

        {/* Message History List */}
        <div className="flex-1 overflow-y-auto p-6 space-y-6 max-w-4xl mx-auto w-full">
          {messages.map((msg) => (
            <div
              key={msg.id}
              className={`flex gap-4 ${msg.sender === 'user' ? 'justify-end' : 'justify-start'}`}
            >
              {msg.sender === 'assistant' && (
                <div className="w-8 h-8 rounded-xl bg-gradient-to-tr from-indigo-600 to-purple-600 flex items-center justify-center text-white shrink-0 shadow-lg shadow-indigo-500/20">
                  <Sparkles className="w-4 h-4" />
                </div>
              )}

              <div className={`space-y-3 max-w-2xl ${msg.sender === 'user' ? 'items-end' : 'items-start'}`}>
                {/* Bubble */}
                <div
                  className={`p-4 rounded-2xl text-xs leading-relaxed ${
                    msg.sender === 'user'
                      ? 'bg-gradient-to-r from-indigo-600 to-purple-600 text-white shadow-lg'
                      : 'bg-slate-900/90 border border-slate-800 text-slate-200'
                  }`}
                >
                  <div className="whitespace-pre-line">{msg.text}</div>
                </div>

                {/* Perplexity-style Collapsible Citations */}
                {msg.citations && msg.citations.length > 0 && (
                  <div className="p-3 rounded-xl bg-slate-950 border border-indigo-900/40 text-xs space-y-2">
                    <div className="text-[11px] font-semibold text-indigo-400 uppercase tracking-wider flex items-center gap-1.5">
                      <Link2 className="w-3 h-3" /> Verified Sources & Citations
                    </div>
                    <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
                      {msg.citations.map((cite, idx) => (
                        <div key={idx} className="p-2 rounded-lg bg-slate-900/80 border border-slate-800 flex items-center justify-between text-[11px]">
                          <div>
                            <p className="font-semibold text-slate-200 line-clamp-1">{cite.title}</p>
                            <p className="text-slate-400 text-[10px]">{cite.source} {cite.page && `• Page ${cite.page}`}</p>
                          </div>
                          <ExternalLink className="w-3 h-3 text-indigo-400" />
                        </div>
                      ))}
                    </div>
                  </div>
                )}

                {/* Actions & Timestamp */}
                <div className="flex items-center gap-3 text-[10px] text-slate-500 px-1">
                  <span>{msg.timestamp}</span>
                  {msg.sender === 'assistant' && (
                    <div className="flex items-center gap-2">
                      <button onClick={() => copyToClipboard(msg.text, msg.id)} className="hover:text-slate-300">
                        {copiedId === msg.id ? <Check className="w-3 h-3 text-emerald-400" /> : <Copy className="w-3 h-3" />}
                      </button>
                      <button className="hover:text-slate-300"><ThumbsUp className="w-3 h-3" /></button>
                      <button className="hover:text-slate-300"><ThumbsDown className="w-3 h-3" /></button>
                    </div>
                  )}
                </div>
              </div>

              {msg.sender === 'user' && (
                <div className="w-8 h-8 rounded-xl bg-slate-800 flex items-center justify-center text-slate-300 font-bold text-xs shrink-0">
                  SZ
                </div>
              )}
            </div>
          ))}
        </div>

        {/* Input Bar & Prompt Pills */}
        <div className="p-6 max-w-4xl mx-auto w-full space-y-3">
          {/* Quick Prompt Pills */}
          <div className="flex items-center gap-2 overflow-x-auto pb-1 text-xs no-scrollbar">
            <button
              onClick={() => handleSend('What is my attendance percentage for CS305?')}
              className="px-3 py-1.5 rounded-full bg-slate-900 border border-slate-800 hover:border-indigo-500/40 text-slate-300 whitespace-nowrap transition"
            >
              📊 Check CS305 Attendance
            </button>
            <button
              onClick={() => handleSend('Show my issued library books and return dates')}
              className="px-3 py-1.5 rounded-full bg-slate-900 border border-slate-800 hover:border-purple-500/40 text-slate-300 whitespace-nowrap transition"
            >
              📚 Library Books Return Date
            </button>
            <button
              onClick={() => handleSend('What are the grading weights for CS310 final project?')}
              className="px-3 py-1.5 rounded-full bg-slate-900 border border-slate-800 hover:border-pink-500/40 text-slate-300 whitespace-nowrap transition"
            >
              📝 CS310 Grading Policy
            </button>
          </div>

          {/* Form */}
          <form
            onSubmit={(e) => {
              e.preventDefault();
              handleSend();
            }}
            className="relative flex items-center"
          >
            <input
              type="text"
              value={input}
              onChange={(e) => setInput(e.target.value)}
              placeholder={`Ask CampusAI anything in ${selectedMode.toUpperCase()} mode...`}
              className="w-full pl-4 pr-12 py-3.5 rounded-2xl border border-slate-800 bg-slate-900 text-slate-100 text-xs placeholder-slate-500 focus:outline-none focus:ring-2 focus:ring-indigo-500 shadow-xl"
            />
            <button
              type="submit"
              disabled={!input.trim()}
              className="absolute right-2.5 p-2 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white transition disabled:opacity-40"
            >
              <Send className="w-4 h-4" />
            </button>
          </form>
        </div>
      </main>
    </div>
  );
}

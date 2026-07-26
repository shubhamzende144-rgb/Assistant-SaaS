'use client';

import React, { useState, useRef, useEffect } from 'react';
import { useRouter } from 'next/navigation';
import { StudentSidebar } from '../../components/Sidebar';
import { api } from '../../lib/api';
import { 
  Send, 
  Sparkles, 
  Bot, 
  Link2, 
  Copy, 
  Check, 
  ThumbsUp, 
  ThumbsDown,
  ExternalLink,
  Loader2,
  AlertCircle
} from 'lucide-react';

interface Citation {
  title: string;
  document_id: string;
  chunk_id: string;
}

interface ChatMessage {
  id: string;
  sender: 'user' | 'assistant';
  text: string;
  timestamp: string;
  citations?: Citation[];
  isError?: boolean;
}

export default function StudentAIChatPage() {
  const router = useRouter();
  const [messages, setMessages] = useState<ChatMessage[]>([
    {
      id: 'welcome_1',
      sender: 'assistant',
      text: "Hello! I am your CampusAI assistant. Ask me anything about your courses, syllabi, department policies, or campus documents.",
      timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
    }
  ]);

  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const [copiedId, setCopiedId] = useState<string | null>(null);

  const messagesEndRef = useRef<HTMLDivElement>(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages, loading]);

  const handleSend = async (textToSend?: string) => {
    const query = textToSend || input;
    if (!query.trim() || loading) return;

    const userMsg: ChatMessage = {
      id: Date.now().toString(),
      sender: 'user',
      text: query.trim(),
      timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
    };

    setMessages(prev => [...prev, userMsg]);
    setInput('');
    setLoading(true);

    try {
      const response = await api.post('/chat/ask', { question: query.trim() });
      const data = response.data;

      const aiMsg: ChatMessage = {
        id: (Date.now() + 1).toString(),
        sender: 'assistant',
        text: data.answer,
        timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
        citations: data.citations || []
      };

      setMessages(prev => [...prev, aiMsg]);
    } catch (err: any) {
      let errorText = "Unable to reach CampusAI.";

      if (err.response) {
        const status = err.response.status;
        if (status === 401) {
          router.push('/login');
          return;
        } else if (status === 429) {
          errorText = "Too many requests. Please wait a moment.";
        } else if (status === 500) {
          errorText = "Server error occurred. Please try again.";
        }
      }

      const errorMsg: ChatMessage = {
        id: (Date.now() + 1).toString(),
        sender: 'assistant',
        text: errorText,
        timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
        isError: true
      };

      setMessages(prev => [...prev, errorMsg]);
    } finally {
      setLoading(false);
    }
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
                CampusAI RAG Assistant <span className="text-[10px] px-2 py-0.5 rounded-full bg-purple-500/20 text-purple-300 border border-purple-500/30 font-mono">Live RAG Engine</span>
              </h1>
              <p className="text-[11px] text-slate-400">Grounded institutional intelligence</p>
            </div>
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
                <div className={`w-8 h-8 rounded-xl ${msg.isError ? 'bg-rose-500/20 text-rose-400 border border-rose-500/30' : 'bg-gradient-to-tr from-indigo-600 to-purple-600 text-white'} flex items-center justify-center shrink-0 shadow-lg`}>
                  {msg.isError ? <AlertCircle className="w-4 h-4" /> : <Sparkles className="w-4 h-4" />}
                </div>
              )}

              <div className={`space-y-3 max-w-2xl ${msg.sender === 'user' ? 'items-end' : 'items-start'}`}>
                {/* Message Bubble */}
                <div
                  className={`p-4 rounded-2xl text-xs leading-relaxed ${
                    msg.sender === 'user'
                      ? 'bg-gradient-to-r from-indigo-600 to-purple-600 text-white shadow-lg'
                      : msg.isError
                      ? 'bg-rose-950/40 border border-rose-800/60 text-rose-200'
                      : 'bg-slate-900/90 border border-slate-800 text-slate-200'
                  }`}
                >
                  <div className="whitespace-pre-line">{msg.text}</div>
                </div>

                {/* Collapsible Citations */}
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
                            <p className="text-slate-400 text-[10px]">Chunk #{idx + 1}</p>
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
                  {msg.sender === 'assistant' && !msg.isError && (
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
                  U
                </div>
              )}
            </div>
          ))}

          {/* Loading Indicator Bubble */}
          {loading && (
            <div className="flex gap-4 justify-start items-start">
              <div className="w-8 h-8 rounded-xl bg-gradient-to-tr from-indigo-600 to-purple-600 flex items-center justify-center text-white shrink-0 shadow-lg shadow-indigo-500/20 animate-pulse">
                <Bot className="w-4 h-4" />
              </div>
              <div className="p-4 rounded-2xl text-xs bg-slate-900/90 border border-slate-800 text-slate-400 flex items-center gap-2">
                <Loader2 className="w-4 h-4 animate-spin text-indigo-400" />
                <span>CampusAI is thinking...</span>
              </div>
            </div>
          )}

          <div ref={messagesEndRef} />
        </div>

        {/* Input Bar & Quick Action Pills */}
        <div className="p-6 max-w-4xl mx-auto w-full space-y-3">
          {/* Quick Prompt Pills */}
          <div className="flex items-center gap-2 overflow-x-auto pb-1 text-xs no-scrollbar">
            <button
              onClick={() => handleSend('What are the required topics for the midterm exam?')}
              disabled={loading}
              className="px-3 py-1.5 rounded-full bg-slate-900 border border-slate-800 hover:border-indigo-500/40 text-slate-300 whitespace-nowrap transition disabled:opacity-50"
            >
              📝 Midterm Exam Topics
            </button>
            <button
              onClick={() => handleSend('What is the grading policy and weight breakdown?')}
              disabled={loading}
              className="px-3 py-1.5 rounded-full bg-slate-900 border border-slate-800 hover:border-purple-500/40 text-slate-300 whitespace-nowrap transition disabled:opacity-50"
            >
              📊 Grading Policy & Weights
            </button>
            <button
              onClick={() => handleSend('What are the rules for computer science laboratory access?')}
              disabled={loading}
              className="px-3 py-1.5 rounded-full bg-slate-900 border border-slate-800 hover:border-pink-500/40 text-slate-300 whitespace-nowrap transition disabled:opacity-50"
            >
              💻 Lab Guidelines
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
              disabled={loading}
              placeholder={loading ? "CampusAI is processing your query..." : "Ask CampusAI anything..."}
              className="w-full pl-4 pr-12 py-3.5 rounded-2xl border border-slate-800 bg-slate-900 text-slate-100 text-xs placeholder-slate-500 focus:outline-none focus:ring-2 focus:ring-indigo-500 shadow-xl disabled:opacity-50"
            />
            <button
              type="submit"
              disabled={loading || !input.trim()}
              className="absolute right-2.5 p-2 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white transition disabled:opacity-40"
            >
              {loading ? <Loader2 className="w-4 h-4 animate-spin" /> : <Send className="w-4 h-4" />}
            </button>
          </form>
        </div>
      </main>
    </div>
  );
}

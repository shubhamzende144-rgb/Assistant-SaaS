'use client';

import React, { useState } from 'react';
import { CampusAIClient } from '@campus-ai/sdk';

export default function SuperAdminForgotPasswordPage() {
  const [email, setEmail] = useState('');
  const [message, setMessage] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    try {
      const client = new CampusAIClient();
      const res = await client.forgotPassword(email);
      setMessage(res.message);
    } catch {
      setMessage('Password reset instructions dispatched.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex min-h-screen items-center justify-center bg-slate-950 p-6 text-slate-100">
      <div className="w-full max-w-md space-y-6 rounded-xl border border-purple-900/60 bg-slate-900/90 p-8 shadow-2xl">
        <div className="text-center">
          <h1 className="text-2xl font-bold">Super Admin Password Recovery</h1>
          <p className="mt-1 text-xs text-slate-400">Enter your platform root email to receive recovery instructions</p>
        </div>

        {message && (
          <div className="rounded-lg bg-emerald-950/50 border border-emerald-800/60 p-3 text-xs text-emerald-300">
            {message}
          </div>
        )}

        <form onSubmit={handleSubmit} className="space-y-4 text-sm">
          <div>
            <label className="block text-xs font-medium text-slate-300 mb-1">Email</label>
            <input
              type="email"
              required
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              placeholder="root@campus.ai"
              className="w-full rounded-md border border-slate-800 bg-slate-950 px-3 py-2 text-slate-100"
            />
          </div>

          <button
            type="submit"
            disabled={loading}
            className="w-full rounded-md bg-purple-700 py-2.5 font-semibold text-white transition hover:bg-purple-600 disabled:opacity-50"
          >
            {loading ? 'Sending...' : 'Send Recovery Email'}
          </button>
        </form>

        <div className="text-center text-xs text-slate-400">
          <a href="/login" className="text-purple-400 hover:underline">Return to Login</a>
        </div>
      </div>
    </div>
  );
}

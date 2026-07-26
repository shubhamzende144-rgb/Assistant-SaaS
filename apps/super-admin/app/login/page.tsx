'use client';

import React, { useState } from 'react';
import { CampusAIClient } from '@campus-ai/sdk';
import { AuthStorage } from '@campus-ai/auth';

export default function SuperAdminLoginPage() {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);
    setLoading(true);

    try {
      const client = new CampusAIClient();
      const res = await client.login({
        email,
        password,
        portal_type: 'SUPER_ADMIN',
      });

      if (res.user_profile.role !== 'SUPER_ADMIN') {
        throw new Error('Access denied. Super Admin credentials required.');
      }

      AuthStorage.setTokens(res.access_token, res.refresh_token, res.user_profile);
      window.location.href = '/dashboard';
    } catch (err: any) {
      setError(err.message || 'Login failed. Invalid super admin credentials.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex min-h-screen items-center justify-center bg-slate-950 p-6 text-slate-100">
      <div className="w-full max-w-md space-y-6 rounded-xl border border-purple-900/60 bg-slate-900/90 p-8 shadow-2xl">
        <div className="text-center">
          <h1 className="text-2xl font-bold bg-gradient-to-r from-purple-400 to-pink-400 bg-clip-text text-transparent">
            Global SaaS Super Admin
          </h1>
          <p className="mt-1 text-xs text-slate-400">Platform Tenant Provisioner & Infrastructure Control</p>
        </div>

        {error && (
          <div className="rounded-lg bg-red-950/50 border border-red-800/60 p-3 text-xs text-red-300">
            {error}
          </div>
        )}

        <form onSubmit={handleSubmit} className="space-y-4 text-sm">
          <div>
            <label className="block text-xs font-medium text-slate-300 mb-1">Super Admin Email</label>
            <input
              type="email"
              required
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              placeholder="root@campus.ai"
              className="w-full rounded-md border border-slate-800 bg-slate-950 px-3 py-2 text-slate-100 placeholder-slate-600 focus:outline-none focus:ring-2 focus:ring-purple-500"
            />
          </div>

          <div>
            <label className="block text-xs font-medium text-slate-300 mb-1">Password</label>
            <input
              type="password"
              required
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              placeholder="••••••••"
              className="w-full rounded-md border border-slate-800 bg-slate-950 px-3 py-2 text-slate-100 placeholder-slate-600 focus:outline-none focus:ring-2 focus:ring-purple-500"
            />
          </div>

          <button
            type="submit"
            disabled={loading}
            className="w-full rounded-md bg-purple-700 py-2.5 font-semibold text-white transition hover:bg-purple-600 disabled:opacity-50"
          >
            {loading ? 'Authenticating Super Admin...' : 'Sign In to Platform Admin'}
          </button>
        </form>

        <div className="text-center text-xs text-slate-400 pt-2 border-t border-slate-800">
          <a href="/forgot-password" className="hover:text-purple-400">Forgot password?</a>
        </div>
      </div>
    </div>
  );
}

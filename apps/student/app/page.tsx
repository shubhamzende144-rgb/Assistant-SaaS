'use client';

import React from 'react';
import { ProtectedRoute } from '@campus-ai/ui';
import { AuthStorage } from '@campus-ai/auth';

export default function StudentDashboardPage() {
  const user = AuthStorage.getUser();

  const handleLogout = () => {
    AuthStorage.clear();
    window.location.href = '/login';
  };

  return (
    <ProtectedRoute allowedRoles={['STUDENT']}>
      <div className="p-8 space-y-6">
        <div className="flex justify-between items-center">
          <div>
            <h1 className="text-2xl font-bold">Welcome Back, {user?.firstName || 'Student'}</h1>
            <p className="text-sm text-slate-500">CampusAI Assistant & Academic Hub ({user?.email})</p>
          </div>
          <button
            onClick={handleLogout}
            className="px-4 py-2 bg-red-600/80 hover:bg-red-600 text-white rounded-md text-xs font-semibold"
          >
            Logout
          </button>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
          <div className="p-4 border rounded-lg bg-card">
            <h3 className="text-xs font-semibold text-slate-400">Attendance Rate</h3>
            <p className="text-2xl font-bold text-emerald-600 mt-1">92.5%</p>
          </div>
          <div className="p-4 border rounded-lg bg-card">
            <h3 className="text-xs font-semibold text-slate-400">Connected Accounts</h3>
            <p className="text-2xl font-bold text-indigo-600 mt-1">3 Connected</p>
          </div>
          <div className="p-4 border rounded-lg bg-card">
            <h3 className="text-xs font-semibold text-slate-400">Library Books Issued</h3>
            <p className="text-2xl font-bold text-amber-600 mt-1">2 Active</p>
          </div>
          <div className="p-4 border rounded-lg bg-card">
            <h3 className="text-xs font-semibold text-slate-400">AI Queries Today</h3>
            <p className="text-2xl font-bold text-purple-600 mt-1">14</p>
          </div>
        </div>
      </div>
    </ProtectedRoute>
  );
}

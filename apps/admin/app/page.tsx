'use client';

import React from 'react';
import { ProtectedRoute } from '@campus-ai/ui';
import { AuthStorage } from '@campus-ai/auth';

export default function CollegeAdminDashboardPage() {
  const user = AuthStorage.getUser();

  const handleLogout = () => {
    AuthStorage.clear();
    window.location.href = '/login';
  };

  return (
    <ProtectedRoute allowedRoles={['COLLEGE_ADMIN', 'SUPER_ADMIN']}>
      <div className="p-8 space-y-6">
        <div className="flex justify-between items-center">
          <div>
            <h1 className="text-2xl font-bold">College Admin Control Center</h1>
            <p className="text-sm text-slate-500">Knowledge Base & Multi-Tenant Management ({user?.email})</p>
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
            <h3 className="text-xs font-semibold text-slate-400">Total Enrolled Students</h3>
            <p className="text-2xl font-bold mt-1">4,250</p>
          </div>
          <div className="p-4 border rounded-lg bg-card">
            <h3 className="text-xs font-semibold text-slate-400">Indexed Knowledge Documents</h3>
            <p className="text-2xl font-bold text-indigo-600 mt-1">1,320</p>
          </div>
          <div className="p-4 border rounded-lg bg-card">
            <h3 className="text-xs font-semibold text-slate-400">Active Connectors</h3>
            <p className="text-2xl font-bold text-emerald-600 mt-1">4 Healthy</p>
          </div>
          <div className="p-4 border rounded-lg bg-card">
            <h3 className="text-xs font-semibold text-slate-400">RAG Vector Count (ChromaDB)</h3>
            <p className="text-2xl font-bold text-purple-600 mt-1">48,920</p>
          </div>
        </div>
      </div>
    </ProtectedRoute>
  );
}

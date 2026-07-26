'use client';

import React from 'react';
import { ProtectedRoute } from '@campus-ai/ui';
import { AuthStorage } from '@campus-ai/auth';

export default function SuperAdminDashboardPage() {
  const user = AuthStorage.getUser();

  const handleLogout = () => {
    AuthStorage.clear();
    window.location.href = '/login';
  };

  return (
    <ProtectedRoute allowedRoles={['SUPER_ADMIN']}>
      <div className="p-8 space-y-6">
        <div className="flex justify-between items-center">
          <div>
            <h1 className="text-2xl font-bold">Platform Super Admin Overview</h1>
            <p className="text-sm text-slate-500">Global SaaS Health, MRR, Vector Storage, & Tenant Metrics ({user?.email})</p>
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
            <h3 className="text-xs font-semibold text-slate-400">Total Provisioned Colleges</h3>
            <p className="text-2xl font-bold mt-1 text-purple-600">38 Institutions</p>
          </div>
          <div className="p-4 border rounded-lg bg-card">
            <h3 className="text-xs font-semibold text-slate-400">Monthly Recurring Revenue</h3>
            <p className="text-2xl font-bold text-emerald-600 mt-1">$48,500</p>
          </div>
          <div className="p-4 border rounded-lg bg-card">
            <h3 className="text-xs font-semibold text-slate-400">ChromaDB Multi-Tenant Collections</h3>
            <p className="text-2xl font-bold text-blue-600 mt-1">38 Namespaces</p>
          </div>
          <div className="p-4 border rounded-lg bg-card">
            <h3 className="text-xs font-semibold text-slate-400">Monthly Token Volume</h3>
            <p className="text-2xl font-bold text-amber-600 mt-1">14.2M Tokens</p>
          </div>
        </div>
      </div>
    </ProtectedRoute>
  );
}

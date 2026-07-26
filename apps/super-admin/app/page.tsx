export default function SuperAdminDashboardPage() {
  return (
    <div className="p-8 space-y-6">
      <h1 className="text-2xl font-bold">Platform Super Admin Overview</h1>
      <p className="text-sm text-slate-500">Global SaaS Health, MRR, Vector Storage, & Tenant Metrics</p>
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
  );
}

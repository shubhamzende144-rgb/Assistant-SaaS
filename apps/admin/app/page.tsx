export default function CollegeAdminDashboardPage() {
  return (
    <div className="p-8 space-y-6">
      <h1 className="text-2xl font-bold">College Admin Control Center</h1>
      <p className="text-sm text-slate-500">Knowledge Base & Multi-Tenant Management</p>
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
  );
}

export default function StudentDashboardPage() {
  return (
    <div className="p-8 space-y-6">
      <div className="flex justify-between items-center">
        <div>
          <h1 className="text-2xl font-bold">Welcome Back, Student</h1>
          <p className="text-sm text-slate-500">CampusAI Assistant & Academic Hub</p>
        </div>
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
  );
}

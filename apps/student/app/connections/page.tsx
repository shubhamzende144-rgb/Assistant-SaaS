export default function StudentConnectionsPage() {
  return (
    <div className="p-6 space-y-4">
      <h1 className="text-xl font-bold">Connected Institutional Accounts</h1>
      <p className="text-sm text-slate-500">Securely link your university accounts to enable personalized AI context retrieval.</p>
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mt-6">
        <div className="p-4 border rounded-lg flex justify-between items-center">
          <div>
            <h3 className="font-semibold">University ERP</h3>
            <p className="text-xs text-slate-500">Sync grades, fees, & official status</p>
          </div>
          <span className="px-2 py-1 bg-emerald-100 text-emerald-800 text-xs rounded font-medium">Connected</span>
        </div>
        <div className="p-4 border rounded-lg flex justify-between items-center">
          <div>
            <h3 className="font-semibold">Library Management</h3>
            <p className="text-xs text-slate-500">Sync borrowed books & due dates</p>
          </div>
          <span className="px-2 py-1 bg-emerald-100 text-emerald-800 text-xs rounded font-medium">Connected</span>
        </div>
        <div className="p-4 border rounded-lg flex justify-between items-center">
          <div>
            <h3 className="font-semibold">LMS (Canvas / Moodle)</h3>
            <p className="text-xs text-slate-500">Sync assignments & course documents</p>
          </div>
          <button className="px-3 py-1 bg-indigo-600 text-white text-xs rounded font-medium">Connect</button>
        </div>
        <div className="p-4 border rounded-lg flex justify-between items-center">
          <div>
            <h3 className="font-semibold">Student Google / M365 Email</h3>
            <p className="text-xs text-slate-500">Sync official announcements</p>
          </div>
          <button className="px-3 py-1 bg-indigo-600 text-white text-xs rounded font-medium">Connect</button>
        </div>
      </div>
    </div>
  );
}

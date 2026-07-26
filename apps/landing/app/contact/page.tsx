export default function ContactPage() {
  return (
    <div className="max-w-md mx-auto px-6 py-16">
      <h1 className="text-2xl font-bold mb-6">Contact Sales</h1>
      <form className="space-y-4">
        <div>
          <label className="text-xs text-slate-400 block mb-1">University Name</label>
          <input className="w-full px-3 py-2 bg-slate-900 border border-slate-800 rounded-md text-sm" placeholder="Stanford University" />
        </div>
        <div>
          <label className="text-xs text-slate-400 block mb-1">Work Email</label>
          <input className="w-full px-3 py-2 bg-slate-900 border border-slate-800 rounded-md text-sm" placeholder="admin@stanford.edu" />
        </div>
        <button type="button" className="w-full py-2.5 bg-indigo-600 font-medium rounded-md text-sm">Request Demo</button>
      </form>
    </div>
  );
}

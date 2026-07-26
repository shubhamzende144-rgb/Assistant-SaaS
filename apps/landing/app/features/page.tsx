export default function FeaturesPage() {
  return (
    <div className="max-w-5xl mx-auto px-6 py-16">
      <h1 className="text-3xl font-bold mb-6">Platform Features</h1>
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div className="border border-slate-800 p-6 rounded-xl bg-slate-900/50">
          <h2 className="text-lg font-bold mb-2">Multi-Tenant Isolation</h2>
          <p className="text-slate-400 text-sm">Every college has dedicated database scoping and ChromaDB vector collections.</p>
        </div>
        <div className="border border-slate-800 p-6 rounded-xl bg-slate-900/50">
          <h2 className="text-lg font-bold mb-2">Institutional RAG</h2>
          <p className="text-slate-400 text-sm">Retrieve answers directly from uploaded PDFs, syllabi, handbooks, and site syncs.</p>
        </div>
        <div className="border border-slate-800 p-6 rounded-xl bg-slate-900/50">
          <h2 className="text-lg font-bold mb-2">Campus Connectors</h2>
          <p className="text-slate-400 text-sm">Seamless connection architecture for ERP, Library, LMS, and Student Email.</p>
        </div>
      </div>
    </div>
  );
}

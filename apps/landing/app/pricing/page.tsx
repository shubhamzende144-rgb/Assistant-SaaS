export default function PricingPage() {
  return (
    <div className="max-w-5xl mx-auto px-6 py-16 text-center">
      <h1 className="text-3xl font-bold mb-4">Transparent Pricing for Universities</h1>
      <p className="text-slate-400 mb-10">Choose the tier that fits your student body size.</p>
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 text-left">
        <div className="border border-slate-800 p-6 rounded-xl bg-slate-900/40">
          <h2 className="text-xl font-bold mb-2">Starter</h2>
          <p className="text-3xl font-black mb-4">$499 <span className="text-sm font-normal text-slate-400">/ mo</span></p>
          <ul className="text-sm space-y-2 text-slate-300">
            <li>Up to 2,000 Students</li>
            <li>Basic RAG Documents</li>
            <li>Standard Connectors</li>
          </ul>
        </div>
        <div className="border border-indigo-500/50 p-6 rounded-xl bg-slate-900">
          <h2 className="text-xl font-bold mb-2">Professional</h2>
          <p className="text-3xl font-black mb-4">$1,499 <span className="text-sm font-normal text-slate-400">/ mo</span></p>
          <ul className="text-sm space-y-2 text-slate-300">
            <li>Up to 10,000 Students</li>
            <li>Custom VectorDB Indexing</li>
            <li>ERP & LMS Deep Sync</li>
          </ul>
        </div>
        <div className="border border-slate-800 p-6 rounded-xl bg-slate-900/40">
          <h2 className="text-xl font-bold mb-2">Enterprise</h2>
          <p className="text-3xl font-black mb-4">Custom</p>
          <ul className="text-sm space-y-2 text-slate-300">
            <li>Unlimited Students</li>
            <li>On-Premise ChromaDB / LLM</li>
            <li>Dedicated SLA & Support</li>
          </ul>
        </div>
      </div>
    </div>
  );
}

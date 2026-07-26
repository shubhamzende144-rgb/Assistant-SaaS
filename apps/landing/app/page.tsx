export default function LandingHomePage() {
  return (
    <div className="max-w-6xl mx-auto px-6 py-20 text-center">
      <h1 className="text-5xl md:text-6xl font-extrabold tracking-tight mb-6 bg-gradient-to-r from-blue-400 via-indigo-300 to-purple-500 bg-clip-text text-transparent">
        Every College Deserves Its Own Secure AI Assistant
      </h1>
      <p className="text-xl text-slate-400 max-w-3xl mx-auto mb-10">
        CampusAI connects RAG with your university's ERP, LMS, Library, and Document systems in an isolated, multi-tenant cloud environment.
      </p>
      <div className="flex justify-center gap-4">
        <a href="/pricing" className="px-6 py-3 rounded-lg bg-indigo-600 hover:bg-indigo-500 font-semibold text-white">
          Explore Pricing & Demo
        </a>
        <a href="/features" className="px-6 py-3 rounded-lg border border-slate-700 hover:bg-slate-900 font-semibold text-slate-300">
          See RAG Pipeline
        </a>
      </div>
    </div>
  );
}

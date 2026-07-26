export default function LoginPage() {
  return (
    <div className="max-w-sm mx-auto px-6 py-20 text-center">
      <h1 className="text-2xl font-bold mb-2">CampusAI Portal Login</h1>
      <p className="text-xs text-slate-400 mb-6">Select your portal to log in</p>
      <div className="space-y-3">
        <a href="http://localhost:3001" className="block w-full py-2.5 bg-blue-600 hover:bg-blue-500 font-medium text-sm rounded-md">
          Student Portal Login
        </a>
        <a href="http://localhost:3002" className="block w-full py-2.5 bg-indigo-600 hover:bg-indigo-500 font-medium text-sm rounded-md">
          College Admin Login
        </a>
        <a href="http://localhost:3003" className="block w-full py-2.5 bg-purple-600 hover:bg-purple-500 font-medium text-sm rounded-md">
          Super Admin Login
        </a>
      </div>
    </div>
  );
}

export default function Sidebar() {
  return (
    <div className="h-full bg-slate-950 border-r border-white/10 p-6 space-y-8">
      <div>
        <h2 className="text-xl font-bold text-white">🚀 SLA</h2>
        <p className="text-xs text-slate-400">Space Launch Analytics</p>
      </div>

      <nav className="space-y-4 text-slate-300">
        <p className="font-semibold text-white">Dashboard</p>
        <p className="opacity-60">Launch Activity</p>
        <p className="opacity-60">Countries</p>
        <p className="opacity-60">Agencies</p>
        <p className="opacity-60">Reliability</p>
      </nav>
    </div>
  );
}

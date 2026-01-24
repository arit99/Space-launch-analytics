function KPI({ label, value, subtitle, gradient }) {
  return (
    <div
      className={`relative overflow-hidden rounded-2xl p-5 text-white shadow-lg ${gradient}`}
    >
      <div className="relative z-10">
        <p className="text-sm opacity-90">{label}</p>
        <p className="text-4xl font-extrabold mt-1">{value}</p>
        <p className="text-xs opacity-80 mt-1">{subtitle}</p>
      </div>

      {/* glow */}
      <div className="absolute -top-10 -right-10 w-32 h-32 bg-white/20 rounded-full blur-2xl" />
    </div>
  );
}

export default KPI;

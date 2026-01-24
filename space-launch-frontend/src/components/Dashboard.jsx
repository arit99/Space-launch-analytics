import { useEffect, useState } from "react";
import {
  getLaunchesPerYear,
  getLaunchesByCountry,
  getSuccessRateByYear,
  getLaunchesByAgency,
} from "../api/analytics";

import LaunchesPerYearChart from "./charts/LaunchesPerYearChart";
import LaunchesByCountryChart from "./charts/LaunchesByCountryChart";
import SuccessByYearChart from "./charts/SuccessByYearChart";
import KPI from "./KPI";
import Sidebar from "./Sidebar";

export default function Dashboard() {
  const [launchesByYear, setLaunchesByYear] = useState([]);
  const [launchesByCountry, setLaunchesByCountry] = useState([]);
  const [successByYear, setSuccessByYear] = useState([]);
  const [launchesByAgency, setLaunchesByAgency] = useState([]);

  useEffect(() => {
    getLaunchesPerYear().then((res) => setLaunchesByYear(res.data));
    getLaunchesByCountry().then((res) => setLaunchesByCountry(res.data));
    getSuccessRateByYear().then((res) => setSuccessByYear(res.data));
    getLaunchesByAgency().then((res) => setLaunchesByAgency(res.data));
  }, []);

  const totalLaunches = launchesByYear.reduce(
    (sum, item) => sum + item.count,
    0,
  );

  return (
    <div className="h-screen bg-slate-900 text-white grid grid-cols-[260px_1fr]">
      {/* SIDEBAR */}
      <Sidebar />

      {/* MAIN CONTENT */}
      <div className="p-6 grid grid-rows-[auto_1fr] gap-6 overflow-hidden">
        {/* TOP KPI STRIP */}
        <div className="grid grid-cols-4 gap-4">
          <KPI
            label="Total Launches"
            value={totalLaunches}
            subtitle="Orbital launches"
            gradient="bg-gradient-to-br from-blue-600 to-cyan-500"
          />
          <KPI
            label="Countries"
            value={launchesByCountry.length}
            subtitle="Launch-capable"
            gradient="bg-gradient-to-br from-purple-600 to-pink-500"
          />
          <KPI
            label="Agencies"
            value={launchesByAgency.length}
            subtitle="Active entities"
            gradient="bg-gradient-to-br from-emerald-600 to-lime-500"
          />
          <KPI
            label="Success Trend"
            value="↑"
            subtitle="Improving over decades"
            gradient="bg-gradient-to-br from-orange-500 to-red-500"
          />
        </div>

        {/* ANALYTICS GRID */}
        <div className="grid grid-cols-3 grid-rows-2 gap-6 h-full">
          {/* HERO: BIG CHART */}
          <div className="col-span-2 row-span-2 bg-slate-900/70 backdrop-blur rounded-2xl p-6 border border-white/10">
            <h2 className="text-xl font-semibold mb-2">
              Global Launch Activity
            </h2>
            <LaunchesPerYearChart data={launchesByYear} />
          </div>

          {/* RIGHT TOP */}
          <div className="bg-slate-900/70 backdrop-blur rounded-2xl p-6 border border-white/10">
            <h3 className="text-lg font-semibold mb-2">
              Launch Share by Country
            </h3>
            <LaunchesByCountryChart data={launchesByCountry} />
          </div>

          {/* RIGHT BOTTOM */}
          <div className="bg-slate-900/70 backdrop-blur rounded-2xl p-6 border border-white/10">
            <h3 className="text-lg font-semibold mb-2">Reliability Trend</h3>
            <SuccessByYearChart data={successByYear} />
          </div>
        </div>
      </div>
    </div>
  );
}

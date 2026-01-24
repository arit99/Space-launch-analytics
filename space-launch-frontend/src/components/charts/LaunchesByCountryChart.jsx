import { PieChart, Pie, Tooltip, ResponsiveContainer, Cell } from "recharts";

const COLORS = [
  "#1976d2",
  "#d32f2f",
  "#388e3c",
  "#fbc02d",
  "#7b1fa2",
  "#00796b",
  "#f57c00",
  "#455a64",
];

function LaunchesByCountryChart({ data }) {
  if (!data || data.length === 0) return null;

  const topCountries = data.slice(0, 8);

  return (
    <div>
      <h3 className="text-xl font-semibold mb-2">
        Launch Share by Country (Top 8)
      </h3>

      <ResponsiveContainer width="100%" height={350}>
        <PieChart>
          <Pie
            data={topCountries}
            dataKey="count"
            nameKey="country"
            outerRadius={140}
            label
          >
            {topCountries.map((_, index) => (
              <Cell key={index} fill={COLORS[index % COLORS.length]} />
            ))}
          </Pie>
          <Tooltip />
        </PieChart>
      </ResponsiveContainer>
    </div>
  );
}

export default LaunchesByCountryChart;

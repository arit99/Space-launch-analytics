import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
  CartesianGrid,
} from "recharts";

function SuccessByYearChart({ data }) {
  if (!data || data.length === 0) return null;

  return (
    <div>
      <h3 className="text-xl font-semibold mb-2">Success Rate by Year</h3>

      <ResponsiveContainer width="100%" height={350}>
        <BarChart data={data}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="year" />
          <YAxis />
          <Tooltip />
          <Bar dataKey="success_rate" fill="#388e3c" />
        </BarChart>
      </ResponsiveContainer>
    </div>
  );
}

export default SuccessByYearChart;

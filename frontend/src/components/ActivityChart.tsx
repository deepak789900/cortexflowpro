import React from "react";
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  CartesianGrid,
  ResponsiveContainer,
  Legend,
} from "recharts";

export interface ActivityChartProps {
  activityData: Record<string, number>;
}

const ActivityChart: React.FC<ActivityChartProps> = ({ activityData }) => {
  const chartData = Object.entries(activityData).map(([name, count]) => ({
    name,
    count,
  }));

  return (
    <div className="h-[400px] w-full bg-white shadow rounded p-4">
      <ResponsiveContainer width="100%" height="100%">
        <BarChart data={chartData} margin={{ top: 20, right: 30, left: 10, bottom: 50 }}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="name" angle={-25} textAnchor="end" interval={0} />
          <YAxis />
          <Tooltip />
          <Legend />
          <Bar dataKey="count" fill="#3b82f6" name="Activity Count" />
        </BarChart>
      </ResponsiveContainer>
    </div>
  );
};

export default ActivityChart;

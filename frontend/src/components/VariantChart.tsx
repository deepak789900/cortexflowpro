import React from "react";
import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, CartesianGrid } from "recharts";

export interface VariantChartProps {
  variantData: { variant: string[]; count: number }[];
}

const VariantChart: React.FC<VariantChartProps> = ({ variantData }) => {
  const chartData = variantData.map((v, i) => ({
    name: v.variant.join("→"),
    count: v.count,
  }));

  return (
    <div className="h-80">
      <ResponsiveContainer width="100%" height="100%">
        <BarChart data={chartData}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="name" interval={0} angle={-30} textAnchor="end" height={100} />
          <YAxis />
          <Tooltip />
          <Bar dataKey="count" fill="#10b981" />
        </BarChart>
      </ResponsiveContainer>
    </div>
  );
};

export default VariantChart;

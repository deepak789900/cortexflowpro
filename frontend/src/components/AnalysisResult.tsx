import React from "react";

interface Variant {
  variant: string[];
  count: number;
}

interface Conformance {
  total_traces: number;
  perfect_fit_traces: number;
  percentage_perfect_fit: number;
  average_trace_fitness: number;
}

interface Props {
  activities: Record<string, number> | null;
  variants: Variant[] | null;
  conformance: Conformance | null;
}

const AnalysisResult: React.FC<Props> = ({ activities, variants, conformance }) => {
  return (
    <div className="p-4 space-y-6">

      {/* Activities Section */}
      <section>
        <h3 className="text-lg font-semibold">🧩 Activities</h3>
        {activities && Object.keys(activities).length > 0 ? (
          <ul className="list-disc list-inside text-gray-800">
            {Object.entries(activities).map(([activity, count]) => (
              <li key={activity}>
                <strong>{activity}</strong>: {count}
              </li>
            ))}
          </ul>
        ) : (
          <p className="text-gray-500">No activity data found.</p>
        )}
      </section>

      {/* Variants Section */}
      <section>
        <h3 className="text-lg font-semibold">📌 Variants</h3>
        {variants && variants.length > 0 ? (
          <ul className="list-disc list-inside text-gray-800">
            {variants.map((v, idx) => (
              <li key={idx}>
                {v.variant.join(" ➜ ")}{" "}
                <span className="text-sm text-gray-500">(×{v.count})</span>
              </li>
            ))}
          </ul>
        ) : (
          <p className="text-gray-500">No variant data available.</p>
        )}
      </section>

      {/* Conformance Section */}
      <section>
        <h3 className="text-lg font-semibold">📊 Conformance</h3>
        {conformance ? (
          <ul className="list-disc list-inside text-gray-800">
            <li>Total Traces: {conformance.total_traces}</li>
            <li>Perfect Fit Traces: {conformance.perfect_fit_traces}</li>
            <li>
              Percentage Perfect Fit:{" "}
              {typeof conformance.percentage_perfect_fit === "number"
                ? `${conformance.percentage_perfect_fit.toFixed(2)}%`
                : "N/A"}
            </li>
            <li>
              Average Trace Fitness:{" "}
              {typeof conformance.average_trace_fitness === "number"
                ? conformance.average_trace_fitness.toFixed(2)
                : "N/A"}
            </li>
          </ul>
        ) : (
          <p className="text-gray-500">Conformance data not available.</p>
        )}
      </section>
    </div>
  );
};

export default AnalysisResult;

import React, { useState } from "react";
import axios from "axios";
import ActivityChart from "../components/ActivityChart";
import VariantChart from "../components/VariantChart";

interface AnalysisResponse {
  activities: Record<string, number>;
  variants: { variant: string[]; count: number }[];
  conformance: {
    total_traces: number;
    perfect_fit_traces: number;
    percentage_perfect_fit: number;
    average_trace_fitness: number;
  };
  image_path: string;
}

const HomePage: React.FC = () => {
  const [file, setFile] = useState<File | null>(null);
  const [analysis, setAnalysis] = useState<AnalysisResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [currentTab, setTab] = useState("Activities");

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    setFile(e.target.files?.[0] || null);
    setAnalysis(null);
    setError("");
    setTab("Activities");
  };

  const handleUpload = async () => {
    if (!file) return;

    const formData = new FormData();
    formData.append("file", file);

    try {
      setLoading(true);
      setError("");

      const response = await axios.post("http://localhost:8000/api/analyze/", formData, {
        headers: { "Content-Type": "multipart/form-data" },
      });

      const { activities, variants, conformance, image_path } = response.data;

      if (activities && variants && conformance && image_path) {
        setAnalysis({ activities, variants, conformance, image_path });
      } else {
        throw new Error("Invalid response structure");
      }
    } catch (err: any) {
      console.error("Analysis error:", err);

      const backendMessage =
        err.response?.data?.detail ||
        err.response?.data?.message ||
        err.message ||
        "Unknown error occurred";

      setError(`⚠️ Error analyzing log file: ${backendMessage}`);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="p-6 max-w-5xl mx-auto">
      <h1 className="text-3xl font-bold mb-4 text-center">📊 CortexFlow – Log Analyzer</h1>

      <div className="flex flex-col sm:flex-row items-center gap-4 mb-6">
        <input
          type="file"
          accept=".csv"
          onChange={handleFileChange}
          className="border p-2 rounded w-full sm:w-auto"
        />
        <button
          onClick={handleUpload}
          disabled={!file || loading}
          className="bg-blue-600 hover:bg-blue-700 text-white px-4 py-2 rounded disabled:opacity-50"
        >
          {loading ? "Analyzing..." : "Upload & Analyze"}
        </button>
      </div>

      {file && (
        <div className="text-gray-600 mb-4 text-sm">Selected file: {file.name}</div>
      )}

      {error && <div className="text-red-600 font-medium mb-4">{error}</div>}

      {analysis && (
        <div className="mt-6">
          <div className="flex border-b border-gray-300 mb-4">
            {["Activities", "Variants", "Conformance", "Petri Net"].map((tab) => (
              <button
                key={tab}
                onClick={() => setTab(tab)}
                className={`px-4 py-2 font-medium ${
                  tab === currentTab
                    ? "border-b-2 border-blue-600 text-blue-600"
                    : "text-gray-500"
                }`}
              >
                {tab}
              </button>
            ))}
          </div>

          {currentTab === "Activities" && (
            <div>
              <h2 className="text-xl font-semibold mb-2">📊 Activities</h2>
              <ul className="list-disc pl-5 text-gray-700">
                {Object.entries(analysis.activities).map(([activity, count]) => (
                  <li key={activity}>
                    {activity}: {count}
                  </li>
                ))}
              </ul>
            </div>
          )}

          {currentTab === "Variants" && (
            <div>
              <h2 className="text-xl font-semibold mb-2">🔀 Variants</h2>
              <ul className="list-disc pl-5 text-gray-700 space-y-1">
                {analysis.variants.map((v, idx) => (
                  <li key={idx}>
                    {v.variant.join(" → ")} ({v.count}x)
                  </li>
                ))}
              </ul>
            </div>
          )}

          {currentTab === "Conformance" && (
            <div>
              <h2 className="text-xl font-semibold mb-2">✅ Conformance</h2>
              <ul className="list-disc pl-5 text-gray-700">
                <li>Total Traces: {analysis.conformance.total_traces}</li>
                <li>Perfect Fit Traces: {analysis.conformance.perfect_fit_traces}</li>
                <li>
                  Perfect Fit %:{" "}
                  {analysis.conformance.percentage_perfect_fit.toFixed(2)}%
                </li>
                <li>
                  Average Trace Fitness:{" "}
                  {analysis.conformance.average_trace_fitness.toFixed(2)}
                </li>
              </ul>
            </div>
          )}

          {currentTab === "Petri Net" && (
            <div>
              <h2 className="text-xl font-semibold mb-2">🖼️ Petri Net</h2>
              <div className="flex flex-col sm:flex-row sm:items-center gap-4">
                <img
                  src={`http://localhost:8000/${analysis.image_path.replace(/\\/g, "/")}`}
                  alt="Petri Net"
                  className="border shadow rounded-lg max-w-full sm:w-2/3"
                />
                <a
                  href={`http://localhost:8000/${analysis.image_path.replace(/\\/g, "/")}`}
                  download
                  className="bg-green-600 hover:bg-green-700 text-white px-4 py-2 rounded text-center w-fit"
                >
                  ⬇️ Download Image
                </a>
              </div>
            </div>
          )}
        </div>
      )}
    </div>
  );
};

export default HomePage;

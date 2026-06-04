import { useState } from "react";
import axios from "axios";
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  CartesianGrid,
  ResponsiveContainer,
} from "recharts";

const API = "http://localhost:8000/api/query/ask";

export default function App() {
  const [question, setQuestion] = useState("");
  const [data, setData] = useState([]);
  const [insight, setInsight] = useState("");
  const [sql, setSql] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleAsk = async () => {
    if (!question.trim()) return;

    setLoading(true);
    setError("");
    setData([]);
    setInsight("");
    setSql("");

    try {
      const res = await axios.post(API, { question });

      setData(res.data.data || []);
      setInsight(res.data.insight || "");
      setSql(res.data.sql_query || "");
    } catch (err) {
      setError(err.response?.data?.error || "Something went wrong");
    } finally {
      setLoading(false);
    }
  };

  const hasData = data.length > 0;

  // Detect if data is suitable for chart (2 columns → category + value)
  const isChartable =
    hasData && Object.keys(data[0]).length === 2;

  const xKey = isChartable ? Object.keys(data[0])[0] : "";
  const yKey = isChartable ? Object.keys(data[0])[1] : "";

  return (
    <div className="min-h-screen bg-gray-100 p-6 flex justify-center">
      <div className="w-full max-w-5xl">

        {/* Header */}
        <div className="text-center mb-8">
          <h1 className="text-4xl font-bold text-gray-800">
            AI SQL Analytics Dashboard
          </h1>
          <p className="text-gray-500 mt-2">
            Ask business questions and get instant insights
          </p>
        </div>

        {/* Input */}
        <div className="flex justify-center gap-3 mb-6">
          <input
            className="w-1/2 p-3 border rounded-lg shadow focus:outline-none focus:ring-2 focus:ring-blue-400"
            placeholder="e.g., Which category has most tickets?"
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
          />

          <button
            onClick={handleAsk}
            className="bg-blue-500 text-white px-6 py-3 rounded-lg shadow hover:bg-blue-600"
          >
            {loading ? "Thinking..." : "Ask"}
          </button>
        </div>

        {/* Error */}
        {error && (
          <div className="text-center text-red-500 mb-4">
            {error}
          </div>
        )}

        {/* Empty State */}
        {!hasData && !loading && !error && (
          <p className="text-center text-gray-400 mt-10">
            Ask a question to see results
          </p>
        )}

        {/* SQL */}
        {sql && (
          <div className="bg-white p-4 rounded-lg shadow mb-6">
            <h3 className="font-semibold mb-2 text-gray-700">
              Generated SQL
            </h3>
            <pre className="bg-gray-100 p-3 rounded text-sm overflow-x-auto">
              {sql}
            </pre>
          </div>
        )}

        {/* Chart */}
        {hasData && (
  <div className="bg-white p-4 rounded-lg shadow mb-6">
    <h3 className="font-semibold mb-4 text-gray-700">
      Visualization
    </h3>

    {isChartable ? (
      // Normal chart (already aggregated)
      <ResponsiveContainer width="100%" height={300}>
        <BarChart data={data}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey={xKey} />
          <YAxis />
          <Tooltip />
          <Bar dataKey={yKey} fill="#3b82f6" />
        </BarChart>
      </ResponsiveContainer>
    ) : (
      // 🔥 AUTO AGGREGATION
      (() => {
        const counts = {};

        data.forEach((row) => {
          const key = row.category || "Unknown";
          counts[key] = (counts[key] || 0) + 1;
        });

        const chartData = Object.keys(counts).map((key) => ({
          category: key,
          count: counts[key],
        }));

        return (
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={chartData}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="category" />
              <YAxis />
              <Tooltip />
              <Bar dataKey="count" fill="#10b981" />
            </BarChart>
          </ResponsiveContainer>
        );
      })()
    )}
  </div>
)}

        {/* Table */}
        {hasData && (
          <div className="bg-white p-4 rounded-lg shadow mb-6">
            <h3 className="font-semibold mb-3 text-gray-700">
              Data Table
            </h3>

            <table className="w-full border border-gray-200">
              <thead className="bg-gray-100">
                <tr>
                  {Object.keys(data[0]).map((key) => (
                    <th
                      key={key}
                      className="p-2 text-left border-b text-sm font-medium text-gray-600"
                    >
                      {key}
                    </th>
                  ))}
                </tr>
              </thead>

              <tbody>
                {data.map((row, index) => (
                  <tr key={index} className="border-b">
                    {Object.values(row).map((val, i) => (
                      <td key={i} className="p-2 text-sm text-gray-700">
                        {val}
                      </td>
                    ))}
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}

        {/* Insight */}
        {insight && (
          <div className="bg-white p-4 rounded-lg shadow">
            <h3 className="font-semibold mb-2 text-gray-700">
              Insight
            </h3>
            <p className="text-gray-600 whitespace-pre-line">
              {insight}
            </p>
          </div>
        )}

      </div>
    </div>
  );
}
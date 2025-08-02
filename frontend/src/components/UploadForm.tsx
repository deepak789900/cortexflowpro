// src/components/UploadForm.tsx

import React, { useState } from "react";
import axios from "axios";
import { UploadCloud } from "lucide-react"; // Optional icon

interface Props {
  onUploadSuccess: (filename: string) => void;
}

const UploadForm: React.FC<Props> = ({ onUploadSuccess }) => {
  const [file, setFile] = useState<File | null>(null);
  const [uploading, setUploading] = useState(false);
  const [error, setError] = useState("");

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!file) return;

    const formData = new FormData();
    formData.append("file", file);

    try {
      setUploading(true);
      setError("");
      const res = await axios.post("http://localhost:8000/api/logs/upload-log", formData, {
        headers: { "Content-Type": "multipart/form-data" },
      });
      onUploadSuccess(res.data.filename);
    } catch (err) {
      console.error("Upload failed:", err);
      setError("❌ Upload failed. Please check your file and try again.");
    } finally {
      setUploading(false);
    }
  };

  return (
    <form
      onSubmit={handleSubmit}
      className="bg-white p-4 rounded-xl shadow-md border border-gray-200 flex flex-col sm:flex-row items-center gap-4 transition-all duration-300"
    >
      <div className="flex flex-col w-full sm:w-auto">
        <label className="text-sm text-gray-600 font-medium mb-1" htmlFor="file">
          Upload CSV Log
        </label>
        <input
          id="file"
          type="file"
          accept=".csv"
          onChange={(e) => setFile(e.target.files?.[0] || null)}
          className="border border-gray-300 px-3 py-2 rounded-lg text-sm w-full sm:w-64 focus:ring-2 focus:ring-blue-500 focus:outline-none transition-all"
        />
      </div>

      <button
        type="submit"
        disabled={!file || uploading}
        className="flex items-center gap-2 bg-green-600 hover:bg-green-700 text-white font-semibold px-4 py-2 rounded-lg disabled:opacity-50 transition-colors"
      >
        <UploadCloud className="w-5 h-5" />
        {uploading ? "Uploading..." : "Upload Log"}
      </button>

      {error && (
        <p className="text-red-600 text-sm sm:ml-4 sm:mt-0 mt-2">{error}</p>
      )}
    </form>
  );
};

export default UploadForm;

# CortexFlow – AI-Powered Enterprise Process Mapper & Automation Recommender

CortexFlow is a full-stack application designed to analyze business process logs, automatically discover workflows, and recommend process improvements using AI. It leverages **process mining**, **data visualization**, and **natural language processing (NLP)** to deliver actionable insights for enterprise automation and optimization.

---

## 🚀 Features

- 📁 Upload event logs in CSV format (with `case_id`, `activity`, and `timestamp`)
- 🔍 Automatic process discovery using PM4Py
- 📊 Interactive visualizations for:
  - Activity frequency chart
  - Process variants
- 🧠 AI-generated summaries of business processes
- 🧾 Extracted keywords and entities from process descriptions
- 📦 Full-stack solution with:
  - FastAPI (Python backend for process mining & NLP)
  - React (Frontend)
  - RESTful API Integration

---

## ⚙️ Technologies Used

### Backend (FastAPI + PM4Py + NLP)
- Python 3.10+
- FastAPI
- PM4Py (Process Mining Library)
- spaCy / NLTK / Transformers (NLP tasks)
- Pandas

### Frontend (React + TypeScript)
- React with TypeScript
- Tailwind CSS
- Axios for API calls
- Charting with Recharts

---

## 🧪 How It Works

1. User uploads a CSV event log (with `case_id`, `activity`, `timestamp`)
2. Backend parses the log, applies process mining (using PM4Py)
3. AI engine summarizes the process, extracts keywords and entities
4. Results are sent to the frontend and visualized as:
   - Activities frequency bar chart
   - Variants sequence flow with counts
   - AI insights (summary, keywords, entities)

---

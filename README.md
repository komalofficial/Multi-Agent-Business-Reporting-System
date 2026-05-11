# 📊 Multi-Agent Business Reporting System

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green.svg)](https://fastapi.tiangolo.com/)
[![LangGraph](https://img.shields.io/badge/LangGraph-Orchestration-orange.svg)](https://langchain-ai.github.io/langgraph/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B.svg)](https://streamlit.io/)

An advanced, production-style AI reporting workflow that leverages a team of specialized agents to transform raw SQL data into executive-level business reports. Built with **LangGraph**, **FastAPI**, and **Google Gemini 1.5 Pro**.

---

## 🚀 Overview

This system automates the end-to-end business intelligence process. Instead of manual data extraction and analysis, a collaborative graph of AI agents handles the heavy lifting:

1.  **Planner Agent**: Architectures the report structure based on user intent.
2.  **SQL Agent**: Translates requirements into optimized SQLite queries.
3.  **Analyst Agent**: Performs statistical analysis and generates visualizations.
4.  **Writer Agent**: Synthesizes findings into professional PDF and PowerPoint documents.

## 🏗️ Architecture

The system is designed with modularity and scalability in mind:

-   **Backend**: FastAPI handles asynchronous report generation triggers.
-   **Orchestration**: LangGraph manages the stateful transition between agents.
-   **Intelligence**: Google Gemini 1.5 Pro powers the reasoning for each agent.
-   **Frontend**: Streamlit provides a sleek, interactive dashboard for users.
-   **Reporting**: Automated generation of `PDF` (via ReportLab) and `PPTX` (via python-pptx).

## 📂 Project Structure

```text
├── agents/             # Specialized AI Agent logic (Planner, SQL, Analyst, Writer)
├── api/                # FastAPI endpoints and backend logic
├── database/           # SQLite models, engine setup, and seed scripts
├── workflows/          # LangGraph state and graph definitions
├── frontend/           # Streamlit dashboard implementation
├── reports/            # Generated PDF and PowerPoint files
├── charts/             # Generated Matplotlib visualizations
├── requirements.txt    # Project dependencies
└── .env.example        # Environment variable template
```

## 🛠️ Getting Started

### 1. Prerequisites
- Python 3.10 or higher
- A Google AI Studio API Key ([Get one here](https://aistudio.google.com/app/apikey))

### 2. Installation & Setup

1. **Clone the repository**:
   ```bash
   git clone https://github.com/Mjawad009/Multi-Agent-Business-Reporting-System.git
   cd Multi-Agent-Business-Reporting-System
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Environment**:
   Create a `.env` file in the root directory:
   ```env
   GOOGLE_API_KEY=your_gemini_api_key_here
   DATABASE_URL=sqlite:///./reporting.db
   ```

4. **Initialize & Seed Database**:
   ```bash
   python database/seed_data.py
   ```

### 3. Running the System

**Start the Backend (FastAPI)**:
```bash
uvicorn api.main:app --host 0.0.0.0 --port 8000
```

**Start the Frontend (Streamlit)**:
```bash
streamlit run frontend/app.py --server.port 3333
```

Now, visit **`http://localhost:3333`** to generate your first report!

## 📈 Features
- ✅ **One-Click Reporting**: Generate complex reports from simple natural language prompts.
- ✅ **Multi-Format Export**: Get results in both PDF for reading and PPTX for presentations.
- ✅ **Automated Visuals**: AI-driven chart generation based on data trends.
- ✅ **Production Ready**: Clean architecture with separated concerns and state management.

## 🤝 Contributing
Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License
This project is licensed under the MIT License.

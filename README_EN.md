# InsightPilot | AI Data Insight Agent

<p align="center">
  <img src="./Images/Banner.png" alt="InsightPilot Banner" width="100%" />
</p>

<p align="right"><a href="./README.md">中文</a></p>

![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)
![Flask](https://img.shields.io/badge/Backend-Flask-black.svg)
![Plotly](https://img.shields.io/badge/Visualization-Plotly-3F4F75.svg)
![LLM](https://img.shields.io/badge/LLM-OpenAI%20Compatible-green.svg)
![Charts](https://img.shields.io/badge/Charts-40%2B_Types-orange.svg)
![License](https://img.shields.io/badge/License-Apache%202.0-yellow.svg)

> An AI data insight agent prototype for business teams. Users can upload Excel / CSV files or connect databases, ask questions in natural language, and let the system handle schema detection, SQL generation, chart recommendation, insight summarization, and report export.

## Product Positioning

InsightPilot focuses on a common business analytics gap: non-technical users often know the question they want to ask, but they get blocked by fields, SQL, chart selection, and written conclusions.

The product goal is to compress the traditional workflow of "find data -> write SQL -> build charts -> write insights" into a traceable conversational experience:

- Ask business questions in natural language
- Detect table structure and field meaning
- Generate and execute SQL
- Recommend suitable charts
- Produce reusable business insights and report materials

---

## Why This Fits an AI PM Portfolio

| PM Capability | How this project demonstrates it |
|---|---|
| User problem framing | Targets business users who need analysis but do not write SQL |
| AI workflow design | Breaks intent, schema detection, SQL, charts, and insights into observable steps |
| Explainable UX | Uses SSE streaming progress to reduce the black-box feeling of AI analysis |
| Data product thinking | Covers data upload, database connection, knowledge base, visualization, and report export |
| Engineering collaboration | Shows understanding of Flask APIs, LLM providers, data connectors, frontend state, and export modules |

---

## Target Users and Scenarios

### Target Users

- Product managers, operators, marketers, and business analysts who need fast answers from data
- Business users who have Excel / CSV files but do not know SQL or BI configuration
- Interns or junior analysts who need AI support for charts, insights, and report materials

### Example Questions

```text
How did sales trend over the last three months?
Which region has the highest profit?
Generate a user growth trend chart.
Are there any outliers in this dataset?
Export the analysis result into a presentation.
```

---

## Core Workflow

```mermaid
flowchart LR
  A[Upload file or connect database] --> B[Ask in natural language]
  B --> C[Detect intent and schema]
  C --> D[Generate and run SQL]
  D --> E[Recommend charts]
  E --> F[Generate insights]
  F --> G[Export Excel / Word / PPT]
```

---

## Feature Map

### 1. Natural Language Analytics

Users do not need to write SQL manually. The agent turns plain language into SQL, query results, chart recommendations, and summaries.

![Data Query](Images/Data_query.png)

### 2. Multiple Data Sources

Supported data sources:

- Files: Excel / CSV
- Databases: SQLite, MySQL, PostgreSQL, SQL Server
- Future expansion: DuckDB, Spark, cloud data warehouses

![Data Preview](Images/Data_preview.png)

### 3. Smart Chart Recommendation

The system includes chart capabilities for comparison, trends, distribution, geospatial analysis, relationships, and part-to-whole views. The agent recommends visualizations based on the query result.

![Auto Generated](Images/Auto_generated_image.png)

### 4. SSE Real-Time Feedback

The analysis process is visible in real time:

```text
[1/4] Reading schema...
[2/4] Generating SQL...
[3/4] Running query...
[4/4] Creating chart and insights...
```

This makes the AI workflow easier to trust, debug, and improve.

### 5. Configurable LLM Providers

The project supports OpenAI SDK Compatible APIs:

- DeepSeek
- OpenAI
- Claude
- Custom `base_url` / `model` / `api_key`

### 6. Analysis and Report Export

Current analysis and delivery capabilities include:

- Outlier handling
- Decile analysis
- K-Means clustering
- Decision tree modeling
- Excel, Word, and PPT export

![Output](Images/Output.png)

### 7. Knowledge Base and MCP Extension

- Upload business knowledge so the agent can better understand a specific industry, product, or company context
- Connect local or remote MCP tools to extend the agent's available actions

![MCP](Images/MCP1.png)

---

## Product Design Notes

### User Journey

1. User enters the system and uploads data
2. The system previews data and detects fields
3. User asks an analysis question in natural language
4. The agent shows progress and returns query results, charts, and conclusions
5. User asks follow-up questions or exports the result

### MVP Boundary

The current version prioritizes the core loop of data input, question answering, query execution, visualization, insight generation, and export. It does not yet focus on advanced permissions, collaboration, or enterprise data governance.

### Roadmap

- Add onboarding and recommended example questions
- Preview generated SQL before execution
- Build evaluation sets for prompts, SQL generation, and chart recommendation
- Add user feedback loops to improve answer quality
- Add PM-oriented metric templates such as retention, conversion, funnel, and cohort analysis

---

## Tech Stack

| Area | Technology |
|---|---|
| Backend | Python, Flask, Flask-CORS |
| Agent / LLM | OpenAI SDK Compatible API, DeepSeek, Claude, OpenAI |
| Data processing | pandas, numpy, SQLAlchemy |
| Databases | SQLite, MySQL, PostgreSQL, SQL Server |
| Visualization | Plotly, Matplotlib, Pyecharts |
| Export | python-docx, python-pptx, openpyxl |
| Frontend | HTML, CSS, JavaScript, SSE |

---

## Quick Start

### Clone and Run

```bash
git clone https://github.com/dangngocmai60483-coder/Insight.git
cd Insight
python -m venv .venv
```

Windows:

```bat
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

macOS / Linux:

```bash
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Then open:

```text
http://127.0.0.1:5001
```

### Startup Scripts

Windows:

```bat
start.bat
```

macOS:

```bash
chmod +x start.command
./start.command
```

---

## Model Configuration

You can configure models in the app or update `LLM/llm_config.json` locally.

Example:

```json
{
  "provider": "openai-compatible",
  "base_url": "https://api.example.com/v1",
  "model": "your-model-name",
  "api_key": "your-api-key"
}
```

---

## Project Structure

```text
Insight/
├── app.py
├── api/                  # Flask API routes
├── agent/                # Agent orchestration, prompts, tool definitions
├── data/                 # Data source connectors and sessions
├── LLM/                  # Model config and recommendation logic
├── Function/
│   ├── Analyze/          # Analysis algorithms
│   ├── Charts_generation/# Chart generation
│   ├── Knowledge/        # Knowledge base
│   └── Output/           # Excel / Word / PPT export
├── templates/            # HTML templates
├── static/               # Frontend assets
└── requirements.txt
```

---

## License

InsightPilot uses the Apache 2.0 License, Copyright © 2026 dangngocmai60483-coder. See the [LICENSE](LICENSE) file for details.

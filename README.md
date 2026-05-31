# InsightPilot

InsightPilot 是一个面向业务数据分析场景的 AI 数据洞察 Agent。它把数据接入、Schema 读取、自然语言问答、SQL / 工具调用、图表生成、洞察总结和报告导出串成一个可运行的本地 Web 应用。

项目适合用来处理 Excel、CSV、SQL 数据库、Google Sheets 或自定义 API 中的业务数据。用户不需要先写 SQL 或配置 BI 看板，可以直接用自然语言提出问题，让 Agent 读取数据结构、选择工具、执行分析并返回可复用的结果。

![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)
![Flask](https://img.shields.io/badge/Backend-Flask-black.svg)
![Plotly](https://img.shields.io/badge/Visualization-Plotly-3F4F75.svg)
![LLM](https://img.shields.io/badge/LLM-OpenAI%20Compatible-green.svg)
![License](https://img.shields.io/badge/License-Apache%202.0-yellow.svg)

## 项目定位

InsightPilot 是一个个人作品集项目，也是一个可本地运行的 AI 数据分析产品原型。项目重点不是只做一个聊天框，而是把业务人员从“拿到数据”到“产出洞察和报告”的链路拆成可追踪、可解释、可交付的 Agent 工作流。

| 维度 | 说明 |
|---|---|
| 目标用户 | 有 Excel / CSV / 数据库数据，但不熟悉 SQL 和 BI 配置的业务、产品、运营、市场或分析人员 |
| 核心链路 | 数据接入 -> Schema 理解 -> 自然语言提问 -> SQL / 工具调用 -> 图表 -> 洞察 -> Dashboard / 报告导出 |
| 展示重点 | AI 应用落地、数据产品理解、Agent 工具编排、前端过程反馈和结果交付 |

## 功能演示

下面是当前前端界面的实际截图：

<p align="center">
  <img src="./docs/assets/insightpilot-demo.png" alt="InsightPilot 功能演示" width="100%" />
</p>

## 功能地图

### 1. 自然语言数据分析

用户上传 Excel / CSV 或连接数据库后，可以直接用自然语言提问。Agent 会围绕当前数据源读取 Schema、选择工具、执行查询、生成图表并组织回答。

<p align="center">
  <img src="./docs/assets/feature-map/feature-overview.png" alt="自然语言数据分析主界面" width="100%" />
</p>

### 2. 多数据源接入

应用支持文件上传、SQLAlchemy 数据库连接、Google Sheets 和自定义 HTTP API。不同数据源进入统一的会话数据源层，供后续查询、分析、图表和导出工具复用。

<p align="center">
  <img src="./docs/assets/feature-map/feature-data-source-connectors.png" alt="多数据源连接入口" width="100%" />
</p>

### 3. Schema 读取与数据预览

数据接入后，系统会读取表结构、字段和样例数据。用户可以在前端查看数据结构和预览表，Agent 也基于真实 Schema 生成 SQL，减少字段猜测。

<p align="center">
  <img src="./docs/assets/feature-map/feature-data-preview.png" alt="数据预览与 Schema 读取" width="100%" />
</p>

### 4. 分析工具与斜杠命令

输入 `/` 可以快速选择专属命令，包括图表、SQL 查询、十分位分析、决策树、K-Means、数据概况、导出、报告、PPT 和 Dashboard 等流程。

<p align="center">
  <img src="./docs/assets/feature-map/feature-command-palette.png" alt="斜杠命令和分析工具" width="100%" />
</p>

### 5. 知识库与 MCP 扩展

业务知识库用于维护指标定义、业务规则和背景知识，帮助 Agent 对齐业务口径。MCP 工具服务器用于把本地或远程外部工具接入 Agent 工作流。

<p align="center">
  <img src="./docs/assets/feature-map/feature-knowledge.png" alt="业务知识库" width="100%" />
</p>

<p align="center">
  <img src="./docs/assets/feature-map/feature-mcp.png" alt="MCP 工具服务器配置" width="100%" />
</p>

## 主要功能

- 自然语言数据分析：输入业务问题，Agent 自动读取 Schema、生成查询、运行分析并组织回答。
- 多数据源接入：支持上传 Excel / CSV，连接 SQLite、MySQL、PostgreSQL、SQL Server 等 SQLAlchemy 数据库，也支持 Google Sheets 和自定义 HTTP API。
- 图表自动生成：内置多类可视化能力，可根据查询结果生成柱状图、折线图、散点图、热力图、地图、桑基图等图表。
- 分析工具调用：支持十分位分析、K-Means 聚类、决策树等可复用分析能力。
- 过程可见：前端通过 SSE 展示 Agent 的执行过程，例如读取数据结构、执行查询、生成图表和导出文件。
- 业务知识库：可以维护指标定义、业务规则和上下文说明，帮助 Agent 降低字段或指标理解偏差。
- MCP 扩展：支持配置 MCP 工具服务器，把外部工具接入 Agent 工作流。
- 结果交付：支持生成 Dashboard，并导出 Excel、Word 报告、PPT 等分析材料。

## AI 落地设计

InsightPilot 的核心判断是：数据分析 Agent 不能只依赖一次性聊天回复，必须把模型能力放进可控工作流。

- Schema 先行：先读取真实表、字段、类型和样例，再生成 SQL，减少字段猜测和 SQL 幻觉。
- 工具约束：用工具 schema 限定 Agent 可调用能力，把查询、图表、分析、导出、知识库、MCP 等动作拆开。
- 过程可见：通过 SSE 展示执行阶段，让用户知道系统正在做什么，也方便定位失败原因。
- 输出确认：对 `/ppt`、`/report`、`/export`、`/dashboard` 这类高成本输出，优先走“先提纲、再确认、后生成”的流程。
- 成本意识：模型配置、上下文窗口和 token 用量展示不是附加项，而是 AI 产品能否稳定演示和复用的基础。

## 工程架构概览

项目采用轻量 Web 应用结构，便于本地运行和作品集演示。

| 层级 | 说明 |
|---|---|
| 前端交互层 | `templates/` 与 `static/` 负责聊天界面、数据预览、模型设置、SSE 消息、确认卡片和 Dashboard 页面 |
| Flask API 层 | `api/` 负责会话、聊天、模型、数据源、知识库、MCP、导出和 Dashboard 路由 |
| Agent 编排层 | `agent/` 负责系统提示词、工具 schema、工具调度、MCP 管理和流式事件 |
| 数据源层 | `data/` 负责文件、数据库连接配置和会话级数据管理 |
| 分析与图表层 | `Function/Analyze/` 与 `Function/Charts_generation/` 负责分析算法和图表生成 |
| 知识与扩展层 | `Function/Knowledge/` 与 MCP 管理模块为 Agent 补充业务上下文和外部工具 |
| 输出层 | `Function/Output/` 负责 Excel、Word、PPT 等报告导出 |

## 使用流程

```mermaid
flowchart LR
  A[连接数据源] --> B[读取 Schema]
  B --> C[自然语言提问]
  C --> D[Agent 选择工具]
  D --> E[查询 / 分析 / 生成图表]
  E --> F[输出洞察]
  F --> G[导出报告或 Dashboard]
```

常见提问示例：

```text
各品类的销售额是多少？
近 12 个月的销售趋势如何？
哪些客户贡献了最多收入？
/chart 各地区业绩对比柱状图
/data 查看数据概况和分布
/kmeans 对客户做聚类分析，K=3
/dashboard 生成可交互销售分析看板
/ppt 生成销售业绩分析演示文稿
```

## 技术栈

| 模块 | 技术 |
|---|---|
| Web 服务 | Flask, Flask-CORS |
| Agent / LLM | OpenAI SDK Compatible API |
| 数据处理 | pandas, numpy, SQLAlchemy |
| 数据源 | Excel, CSV, SQLite, MySQL, PostgreSQL, SQL Server, Google Sheets, HTTP API |
| 可视化 | Plotly, Matplotlib, Pyecharts |
| 导出 | openpyxl, python-docx, python-pptx |
| 前端 | HTML, CSS, JavaScript, SSE |

## 快速开始

在项目根目录创建虚拟环境并安装依赖：

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

macOS / Linux:

```bash
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

启动后访问：

```text
http://127.0.0.1:5001
```

也可以使用项目内置启动脚本：

```bat
start.bat
```

```bash
chmod +x start.command
./start.command
```

## 模型配置

应用支持 OpenAI-compatible API。可以在页面左侧的模型设置中配置，也可以修改 `LLM/llm_config.json`。

示例结构：

```json
{
  "provider": "openai-compatible",
  "base_url": "https://api.example.com/v1",
  "model": "your-model-name",
  "api_key": "your-api-key"
}
```

建议不要把真实 API Key 提交到公开仓库。

## 项目结构

```text
InsightPilot-Agent/
├── app.py
├── api/                  # Flask API 路由
├── agent/                # Agent 编排、提示词、工具 schema、MCP 管理
├── data/                 # 数据源连接器和会话数据
├── LLM/                  # 模型配置和模型能力管理
├── Function/
│   ├── Analyze/          # 分析算法
│   ├── Charts_generation/# 图表生成
│   ├── Knowledge/        # 业务知识库
│   └── Output/           # Excel / Word / PPT 导出
├── templates/            # 页面模板
├── static/               # 前端样式、脚本和静态资源
├── docs/                 # 项目文档与演示图
├── uploads/              # 上传文件
├── outputs/              # 生成结果
└── requirements.txt
```

## 当前边界

InsightPilot 当前定位是本地可运行的 AI 数据分析原型，不是完整企业级 BI 平台。权限管理、审计、多租户、多人协作、生产级监控和企业数据治理不在当前 MVP 范围内。

## License

本项目使用 Apache 2.0 License，详见 [LICENSE](LICENSE)。

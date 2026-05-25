# InsightPilot｜AI 数据洞察 Agent 作品集项目

<p align="center">
  <img src="./Images/Banner.png" alt="InsightPilot Banner" width="100%" />
</p>

<p align="right"><a href="./README_EN.md">English</a></p>

> 一个面向业务数据分析场景的 AI Data Agent 原型。项目重点不是做一个聊天框，而是把“业务人员从数据到洞察”的链路拆成可追踪、可解释、可交付的 AI 工作流。

| 维度 | 说明 |
|---|---|
| 目标用户 | 有 Excel / CSV / 数据库数据，但不熟悉 SQL 和 BI 配置的业务同学、产品/运营/市场/分析人员 |
| 核心链路 | 数据接入 -> Schema 理解 -> SQL / 工具调用 -> 图表 -> 洞察 -> Dashboard / 报告导出 |
| 最值得看 | 项目故事、PRD、竞品分析、AI 落地思考、工程架构、10 分钟 Demo 路径 |

![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)
![Flask](https://img.shields.io/badge/Backend-Flask-black.svg)
![Plotly](https://img.shields.io/badge/Visualization-Plotly-3F4F75.svg)
![LLM](https://img.shields.io/badge/LLM-OpenAI%20Compatible-green.svg)
![Charts](https://img.shields.io/badge/Charts-40%2B_Types-orange.svg)
![License](https://img.shields.io/badge/License-Apache%202.0-yellow.svg)

## 这个项目展示什么能力

InsightPilot 是一个个人项目，也是一个真实可运行的产品原型。这个仓库展示的不只是“会用 AI 做数据问答”，而是从问题定义到工程落地的完整链路。

| 能力维度 | 项目体现 |
|---|---|
| AI 应用落地能力 | 将意图理解、Schema 读取、SQL 生成、工具调用、图表推荐、洞察总结和导出交付拆成可观察流程 |
| 从 0 到 1 推进能力 | 明确目标用户、MVP 边界、核心旅程、优先级和后续迭代路线 |
| 产品思考 | 从业务查数断点出发，判断为什么需要 Agent 工作流，而不是只加一个通用聊天入口 |
| 工程理解 | 理解 Flask API、Agent 编排、工具 schema、数据连接器、知识库、MCP、导出模块和前端 SSE 的边界 |
| 数据产品理解 | 覆盖数据接入、字段理解、查询分析、图表表达、报告交付和复用的闭环 |

## 项目故事：从业务查数断点出发

很多业务同学并不是没有数据，也不是没有问题，而是卡在四个断点上：不知道字段含义、不会写 SQL、不确定应该用什么图表、难以把查询结果组织成可以汇报的结论。

InsightPilot 的切入点是把这条链路产品化：用户上传 Excel / CSV 或连接数据库后，用自然语言提出业务问题；系统读取真实 Schema，生成并执行查询，推荐图表，输出洞察，并进一步生成 Dashboard、Excel、Word 或 PPT 等交付物。

这个项目不是虚构公司系统，也不是完整企业 BI 平台。它是一个面向个人作品集的 AI 数据分析原型，用来证明我能把一个 AI 应用从用户问题、产品流程、风险边界和工程实现几个层面串起来。

## 核心体验

```mermaid
flowchart LR
  A[上传文件或连接数据源] --> B[预览数据与读取 Schema]
  B --> C[自然语言提出业务问题]
  C --> D[Agent 选择工具并生成 SQL]
  D --> E[执行查询或分析算法]
  E --> F[生成图表与业务洞察]
  F --> G[导出报告或生成 Dashboard]
```

典型使用路径：

1. 上传 `Excel / CSV`，或连接 SQLite、MySQL、PostgreSQL、SQL Server 等数据源。
2. 先查看数据预览和字段结构，确认数据可用。
3. 输入自然语言问题，例如“最近 12 个月销售趋势如何？”。
4. Agent 读取 Schema，选择查询、图表、分析或导出工具。
5. 前端通过 SSE 展示执行过程，用户看到系统正在读字段、生成 SQL、执行查询还是生成图表。
6. 用户继续追问，或将结果导出为 Excel、Word、PPT、Dashboard。

## Demo 与阅读路径

如果你是面试官，建议按下面路径阅读：

| 阅读目标 | 文档 |
|---|---|
| 先理解为什么做这个项目 | [InsightPilot 项目故事](docs/case-study.md) |
| 查看产品定义、目标用户、MVP 和指标 | [InsightPilot PRD](docs/prd.md) |
| 了解同类产品对比和定位取舍 | [竞品分析](docs/competitive-analysis.md) |
| 了解 AI 工作流、SQL 风险、评估和成本意识 | [AI 落地思考](docs/ai-product-thinking.md) |
| 查看后端、Agent、数据源、导出和前端边界 | [工程架构说明](docs/architecture.md) |
| 复现一条 10 分钟面试演示路线 | [面试演示指南](docs/demo-guide.md) |
| 查看当前限制和后续迭代优先级 | [Roadmap](docs/roadmap.md) |

推荐演示问题：

```text
各品类销售额是多少？
最近 12 个月销售趋势如何？
哪些客户贡献了最多收入？
/chart 各地区业绩对比柱状图
/data 查看数据概况和分布
/dashboard 生成销售分析看板
```

## 功能地图

### 1. 自然语言数据分析

用户无需手写 SQL，只需要输入业务问题。Agent 会自动完成 SQL 生成、数据查询、图表推荐和分析总结。

![Data Query](Images/Data_query.png)

### 2. 多数据源接入

支持上传和连接多种数据源：

- 文件：Excel / CSV
- 数据库：SQLite、MySQL、PostgreSQL、SQL Server
- 可扩展方向：DuckDB、Spark、云端数据仓库

![Data Preview](Images/Data_preview.png)

### 3. 智能图表推荐

系统内置 40+ 类图表能力，覆盖对比、趋势、分布、地理、关系、占比等分析场景。Agent 会根据查询结果自动选择更合适的可视化方式。

![Auto Generated](Images/Auto_generated_image.png)

### 4. 分析过程反馈

前端通过 SSE 展示 Agent 当前动作，让分析过程不是黑盒：

```text
[1/4] 正在读取数据结构...
[2/4] 正在生成 SQL...
[3/4] 正在执行查询...
[4/4] 正在生成图表与洞察...
```

### 5. 知识库与 MCP 扩展

- 知识库：补充业务指标口径、字段解释和行业背景，降低字段语义误解。
- MCP：支持连接本地或远程 MCP 服务，扩展 Agent 可调用的外部工具。

![MCP](Images/MCP1.png)

### 6. 分析与报告输出

当前支持十分位分组、K-Means 聚类、决策树建模等分析能力，以及 Excel、Word、PPT、Dashboard 等交付能力。

![Output](Images/Output.png)

## AI 落地设计

InsightPilot 的核心判断是：数据分析 Agent 不能只依赖一次性聊天回复，必须把模型能力放进可控工作流。

- Schema 先行：先读取真实表、字段、类型和样例，再生成 SQL，减少字段猜测和 SQL 幻觉。
- 工具约束：用工具 schema 限定 Agent 可调用能力，把查询、图表、导出、知识库、MCP 等动作拆开。
- 过程可见：通过 SSE 展示执行阶段，让用户知道系统正在做什么，也方便定位失败原因。
- 输出确认：对 `/ppt`、`/report`、`/export`、`/dashboard` 这类高成本输出，优先走“先提纲、再确认、后生成”的流程。
- 成本意识：模型配置、上下文窗口和 token 用量展示不是附加项，而是 AI 产品能否稳定演示和复用的基础。

## 工程架构概览

项目采用轻量 Web 应用结构，便于本地运行和面试演示。

| 层级 | 说明 |
|---|---|
| 前端交互层 | `templates/` 与 `static/` 负责聊天界面、数据预览、模型设置、SSE 消息和确认卡片 |
| Flask API 层 | `api/` 负责会话、聊天、模型、数据源、知识库、MCP、导出和 Dashboard 路由 |
| Agent 编排层 | `agent/` 负责系统提示词、工具 schema、工具调度、MCP 管理和流式事件 |
| 数据源层 | `data/` 负责文件、数据库连接配置和会话级数据管理 |
| 分析与图表层 | `Function/Analyze/` 与 `Function/Charts_generation/` 负责分析算法和图表生成 |
| 知识与扩展层 | `Function/Knowledge/` 与 MCP 管理模块为 Agent 补充业务上下文和外部工具 |
| 输出层 | `Function/Output/` 负责 Excel、Word、PPT 等报告导出 |

## 快速开始

### 方式一：克隆仓库运行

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

启动后访问：

```text
http://127.0.0.1:5001
```

### 方式二：使用启动脚本

Windows:

```bat
start.bat
```

macOS:

```bash
chmod +x start.command
./start.command
```

## 模型配置

可以在应用内配置模型，也可以根据本地环境修改 `LLM/llm_config.json`。

常见配置项：

```json
{
  "provider": "openai-compatible",
  "base_url": "https://api.example.com/v1",
  "model": "your-model-name",
  "api_key": "your-api-key"
}
```

项目支持通过 OpenAI-compatible API 接入不同模型，例如 DeepSeek、OpenAI、Claude，或使用自定义 `base_url / model / api_key`。

## 当前边界

这个仓库展示的是个人项目和真实产品原型，不是企业级 BI 成品。当前边界包括：

- 权限、审计、多租户和企业数据治理不是当前 MVP 范围。
- 多人协作、版本管理和复杂审批流尚未实现。
- SQL 生成仍可能受字段命名、业务口径和模型稳定性影响，需要 Schema、知识库和执行反馈共同兜底。
- 当前更适合本地演示和作品集展示，生产级部署还需要补充安全、监控、评估集和数据权限设计。

## 项目结构

```text
Insight/
├── app.py
├── api/                  # Flask API 路由
├── agent/                # Agent 编排、Prompt、工具定义
├── data/                 # 数据源连接与会话管理
├── LLM/                  # 模型配置与推荐逻辑
├── Function/
│   ├── Analyze/          # 分析算法
│   ├── Charts_generation/# 图表生成
│   ├── Knowledge/        # 知识库
│   └── Output/           # Excel / Word / PPT 导出
├── templates/            # 页面模板
├── static/               # 前端资源
└── requirements.txt
```

## License

InsightPilot 使用 Apache 2.0 许可证，版权所有 © 2026 dangngocmai60483-coder。详情请参阅 [LICENSE](LICENSE) 文件。

# InsightPilot｜AI 数据洞察产品原型

<p align="center">
  <img src="./Images/Banner.png" alt="InsightPilot Banner" width="100%" />
</p>

<p align="right"><a href="./README_EN.md">English</a></p>

![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)
![Flask](https://img.shields.io/badge/Backend-Flask-black.svg)
![Plotly](https://img.shields.io/badge/Visualization-Plotly-3F4F75.svg)
![LLM](https://img.shields.io/badge/LLM-OpenAI%20Compatible-green.svg)
![Charts](https://img.shields.io/badge/Charts-43_Types-orange.svg)
![License](https://img.shields.io/badge/License-Apache%202.0-yellow.svg)

> 一个面向业务团队的 AI 数据洞察 Agent 原型。用户上传 Excel / CSV 或连接数据库后，可以直接用自然语言提出业务问题，系统自动完成数据结构识别、SQL 生成、图表推荐、洞察总结与报告导出。

## 产品定位

InsightPilot 解决的是业务分析中的高频断点：非技术用户知道自己想问什么，却常常卡在找字段、写 SQL、选图表和组织结论上。

产品目标是把传统的“找数 -> 写 SQL -> 做图 -> 写分析结论”压缩为一个可追踪的对话式流程，让用户在同一个界面完成：

- 用自然语言表达分析问题
- 自动识别数据表结构和字段含义
- 生成并执行 SQL 查询
- 根据结果推荐合适图表
- 输出可复用的业务洞察和报告材料

---

## 为什么适合作为 AI 产品经理作品集

这个项目不只是一个“能聊天的数据工具”，它覆盖了 AI 产品经理需要理解的几个关键问题：

| 能力维度 | 项目体现 |
|---|---|
| 用户问题定义 | 聚焦业务人员不会 SQL、分析链路割裂、结论产出慢的问题 |
| AI 工作流设计 | 将意图理解、Schema 识别、SQL 生成、图表推荐、洞察总结拆成可观察步骤 |
| 可解释体验 | 通过 SSE 流式进度展示 Agent 当前动作，降低黑盒感 |
| 数据产品思维 | 支持文件、数据库、知识库、图表、报告导出等完整分析链路 |
| 工程协作理解 | 能读懂 Flask、LLM Provider、数据源、前端交互和导出模块的边界 |

---

## 目标用户与核心场景

### 目标用户

- 需要快速查看经营数据的产品经理、运营、市场和商业分析人员
- 有 Excel / CSV 数据，但不熟悉 SQL 和 BI 工具配置的业务同学
- 希望用 AI 快速生成图表、结论和汇报材料的实习生或初级分析人员

### 典型问题

```text
最近三个月销售额趋势如何？
哪个地区利润最高？
帮我生成用户增长趋势图
这个数据里有没有异常值？
把分析结果导出成一份汇报材料
```

---

## 核心体验流程

```mermaid
flowchart LR
  A[上传文件或连接数据库] --> B[自然语言提问]
  B --> C[识别意图与数据结构]
  C --> D[生成并执行 SQL]
  D --> E[推荐图表]
  E --> F[生成业务洞察]
  F --> G[导出 Excel / Word / PPT]
```

---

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

系统内置多类型图表能力，覆盖对比、趋势、分布、地理、关系、占比等分析场景。Agent 会根据查询结果自动选择更合适的可视化方式。

![Auto Generated](Images/Auto_generated_image.png)

### 4. SSE 流式分析反馈

分析过程实时展示，用户可以看到 Agent 当前处于哪个步骤：

```text
[1/4] 正在读取数据结构...
[2/4] 正在生成 SQL...
[3/4] 正在执行查询...
[4/4] 正在生成图表与洞察...
```

这种设计让 AI 分析过程更透明，也更适合定位错误和优化提示词。

### 5. 多模型兼容

支持通过 OpenAI SDK Compatible API 接入不同模型：

- DeepSeek
- OpenAI
- Claude
- 自定义 `base_url` / `model` / `api_key`

### 6. 分析与报告输出

当前支持的数据分析和交付能力包括：

- 异常值处理
- 十分位分组分析
- K-Means 聚类分析
- 决策树建模
- Excel、Word、PPT 报告导出

![Output](Images/Output.png)

### 7. 知识库与 MCP 扩展

- 支持上传业务知识，让 Agent 更理解特定行业、产品或企业语境
- 支持连接本地或远程 MCP，扩展 Agent 可调用的外部工具

![MCP](Images/MCP1.png)

---

## 产品设计重点

### 用户路径

1. 用户进入系统并上传数据
2. 系统完成数据预览和字段识别
3. 用户用自然语言提出分析问题
4. Agent 展示分析进度，并返回查询结果、图表和结论
5. 用户继续追问或导出报告

### MVP 边界

当前版本优先保证“数据接入 -> 提问 -> 查询 -> 图表 -> 洞察 -> 导出”的闭环，不追求复杂权限、多人协作和企业级数据治理。

### 后续可优化方向

- 增加新手引导和示例问题推荐
- 在执行 SQL 前提供查询预览和风险提示
- 建立 Prompt / SQL / 图表推荐的评估集
- 增加用户反馈机制，用于优化回答质量
- 增加面向产品经理的指标模板，例如留存、转化、漏斗和 cohort 分析

---

## 技术栈

| 模块 | 技术 |
|---|---|
| 后端 | Python, Flask, Flask-CORS |
| Agent / LLM | OpenAI SDK Compatible API, DeepSeek, Claude, OpenAI |
| 数据处理 | pandas, numpy, SQLAlchemy |
| 数据库 | SQLite, MySQL, PostgreSQL, SQL Server |
| 可视化 | Plotly, Matplotlib, Pyecharts |
| 报告导出 | python-docx, python-pptx, openpyxl |
| 前端 | HTML, CSS, JavaScript, SSE |

---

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

---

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

---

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

---

## License

InsightPilot 使用 Apache 2.0 许可证，版权所有 © 2026 dangngocmai60483-coder。详情请参阅 [LICENSE](LICENSE) 文件。

# InsightPilot 工程架构说明

## 架构目标

InsightPilot 的工程架构目标不是做一个完整企业级 BI 平台，而是验证“业务数据到可交付洞察”的 AI Agent 原型闭环。系统把数据接入、Schema 理解、工具调用、SQL 查询、图表生成、知识补充、Dashboard 与报告导出拆成相对清晰的层次，方便在面试或作品集场景中解释每一层的职责、边界和可扩展点。

这个架构服务三个核心目标：

- 让业务用户可以用自然语言提出分析问题，而不是先写 SQL 或选择复杂 BI 配置。
- 让 Agent 的关键动作可追踪，包括读取 Schema、调用工具、生成图表、返回导出提纲和执行确认。
- 保持个人项目原型的工程边界，优先打通端到端体验，暂不承担企业权限、多人协作和数据治理能力。

## 总体架构

```mermaid
flowchart LR
  Frontend[Frontend] --> FlaskAPI[Flask API]
  FlaskAPI --> BusinessAgent[BusinessAgent]
  BusinessAgent --> Tools[Tools]
  Tools --> DataSource[DataSource]
  Tools --> ChartGeneration[Chart Generation]
  Tools --> KnowledgeBase[Knowledge Base]
  BusinessAgent --> MCPManager[MCP Manager]
  Tools --> OutputExport[Output Export]
  OutputExport --> Frontend
  ChartGeneration --> Frontend
```

整体链路可以理解为：前端收集用户问题和斜杠命令，通过 Flask API 建立会话并发起 SSE 流式对话；`BusinessAgent` 根据系统提示词、工具 schema、当前数据源和命令上下文决定调用哪些工具；数据源层执行 Schema 读取和 SQL 查询；分析与图表层生成可嵌入页面的图表结果；知识库与 MCP 扩展层补充业务定义和外部工具能力；输出层负责 Excel / Word / PPT / Dashboard 等交付物；前端再把文本、工具状态、图表、确认卡片和下载结果组织成可操作界面。

## 后端 API 层

后端 API 以 Flask Blueprint 组织，核心会话入口在 `api/chat.py`。这个文件负责创建和清空会话、提供图表 HTML 访问地址、处理停止请求，并通过 `/api/session/<sid>/chat` 将 Agent 事件包装成 SSE 流返回给前端。

`api/chat.py` 里的 `_build_agent` 会从会话状态和模型配置中构造 `BusinessAgent`，把当前数据源、模型参数、图表存储、配色方案和 session_id 传入 Agent。这样 API 层只处理 Web 会话、模型配置和事件转发，不直接承载分析逻辑。

周边 API 按功能拆分，例如数据源、模型、知识库、MCP、Dashboard 和导出相关接口分别放在 `api/datasource.py`、`api/models.py`、`api/knowledge.py`、`api/mcp.py`、`api/dashboard.py` 和 `api/output.py` 中。作品集讲述时，可以把它概括为“API 层负责把前端操作转换成稳定的 Agent 会话和产品功能入口”。

## Agent 编排层

Agent 编排核心在 `agent/agent.py`。`BusinessAgent` 组合了 `DataToolsMixin` 和 `ExportToolsMixin`，既能调用数据分析工具，也能处理 Excel、报告、PPT 和 Dashboard 等输出工具。

工具定义集中在 `agent/tools_schema.py`。这里的 `AGENT_TOOLS` 把 `query_knowledge`、`get_schema`、`query_data`、`create_analysis_table`、`run_analysis`、`generate_chart` 等能力以函数调用 schema 暴露给模型。这个设计的价值在于：模型不是自由发挥执行代码，而是在受约束的工具集合里完成分析流程。

数据类工具实现主要在 `agent/tools_data.py`，导出类工具实现主要在 `agent/tools_export.py`。`agent/agent.py` 还包含对 `/ppt`、`/report`、`/export`、`/dashboard` 等命令的确认分支：先让模型生成提纲或配置，再由用户确认后执行真实导出，降低高成本输出失控的风险。

## 数据源层

数据源抽象在 `data/connector.py`。它定义了 `DataSource` 基类，并提供 `get_schema`、`execute_query`、`create_analysis_table` 等统一接口。Excel 文件会被加载到内存 SQLite 中，SQL 类数据源则通过连接配置执行查询。

这个设计让 Agent 不需要关心底层数据来自 Excel、CSV、SQL 数据库、Google Sheets 还是自定义 API。只要新的数据源实现同样接口，就可以被上层工具复用。当前作品集演示优先使用 `uploads/测试数据.xlsx`，因为它能稳定覆盖上传、Schema、查询、图表和 Dashboard 生成链路。

数据源层的边界是“提供可信 Schema 和可执行查询结果”，不负责替模型判断业务问题，也不负责前端展示。这样可以把 SQL 执行失败、字段不存在、数据为空等问题明确反馈给 Agent 和用户。

## 分析与图表层

分析能力由 `Function/Analyze/` 下的分析模板和 `Function/Analyze/registry.py` 统一注册，适合沉淀分层、聚类、决策树等可复用算法。Agent 可以通过数据工具把原始数据整理成分析表，再调用内置分析或 SQL 查询产出结果。

图表生成能力在 `Function/Charts_generation/`。其中 `Function/Charts_generation/chart_generate.py` 和 `Function/Charts_generation/charts/registry.py` 承担图表类型选择、图表模块调用和 HTML 结果生成。生成后的图表 HTML 由后端保存，并通过 `api/chat.py` 的图表访问接口返回给前端。

这一层的设计重点是把“分析数据”和“表达数据”分开：查询结果先形成结构化表，再根据问题类型选择柱状图、折线图、饼图、热力图、桑基图等可视化表达，避免所有问题都用同一种图表承载。

## 知识库与 MCP 扩展

知识库能力由 `Function/Knowledge/knowledge_base.py` 提供，用来保存指标定义、业务规则和上下文说明。Agent 在遇到 DAU、LTV、留存率等命名指标时，可以先调用 `query_knowledge` 获取标准口径，再生成 SQL 或分析方案。

MCP 扩展能力由 Agent 层的 MCP 管理器接入，核心入口在 `agent/mcp_manager.py`，对外可以通过 `api/mcp.py` 管理工具服务。MCP 的定位是让个人原型具备扩展外部工具的能力，例如后续接入内部查询服务、文档检索、业务系统 API 或自动化执行工具。

这两部分共同解决“模型只靠当前表结构容易误解业务语义”的问题：知识库提供项目内可控的业务上下文，MCP Manager 提供更开放的工具扩展边界。

## 输出层

输出层主要在 `Function/Output/` 和 `agent/tools_export.py`。当前已经覆盖 Excel、Word 报告、PPT 和 Dashboard 等交付物方向，其中 Excel 导出可用于保存查询或分析表，Word 报告适合沉淀分析结论，PPT 适合面试演示中的汇报表达，Dashboard 适合把多个指标和图表组合成看板。

输出层采用“先提纲、再确认、后生成”的交互方式。对于 `/ppt`、`/report`、`/export`、`/dashboard` 这类命令，Agent 先返回结构化提纲或配置，前端展示确认卡片，用户确认后再调用真实导出工具。这是 AI 产品落地中的重要风险控制：把高成本、强副作用或用户需要检查的动作放在确认之后。

## 前端交互层

前端主要通过 `static/js/agent_chat.js` 承载聊天、斜杠命令、SSE 事件处理、工具状态展示、图表嵌入和确认卡片交互。它不是简单的输入框，而是把 Agent 的过程反馈转成用户可理解的工作流界面。

典型交互包括：

- 普通自然语言问题：展示模型思考后的文本、SQL 查询结果和图表。
- `/chart`：强调图表生成和可视化解释。
- `/data`：强调数据概况、字段和分布。
- `/dashboard`：生成看板提纲并等待用户确认。
- `/ppt`、`/report`、`/export`：先展示交付物结构，再确认生成。

前端层的职责是降低黑盒感。用户能看到工具开始、工具结果、图表输出、错误提示和导出确认，而不是只等待一个最终答案。

## 工程边界与可扩展点

当前工程边界是个人项目和真实产品原型：它展示了 AI Data Agent 的端到端落地方式，但没有把权限、审计、多人协作、企业语义层、任务调度和生产级监控作为当前范围。

可扩展点主要包括：

- 新数据源：在 `data/connector.py` 的接口约束下增加更多数据库、云表格或业务 API 连接器。
- 新工具：在 `agent/tools_schema.py` 注册工具 schema，并在 `agent/tools_data.py` 或独立模块中实现工具逻辑。
- 新图表：在 `Function/Charts_generation/charts/` 增加图表模块，并接入图表 registry。
- 新知识口径：通过 `Function/Knowledge/knowledge_base.py` 扩展指标定义、SQL 模板和业务规则。
- 新 MCP 服务：通过 MCP Manager 接入外部工具，把 Agent 从本地数据分析扩展到更多业务系统。
- 新输出形态：在 `Function/Output/` 中增加模板化报告、更多 PPT 风格或轻量 BI 页面。

这套边界让项目既能在 GitHub 上清楚表达工程理解，也能为后续迭代留下足够空间。

---

[返回 README](../README.md)

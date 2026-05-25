# GitHub Portfolio Packaging Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Turn the GitHub repository into a Chinese-first portfolio entry that clearly demonstrates project story, product thinking, AI application delivery, and engineering understanding.

**Architecture:** Keep product code unchanged and add a documentation layer around the existing Flask + Agent + data analytics system. `README.md` becomes the top-level portfolio gateway; the new `docs/` files provide deeper product, AI, competitive, architecture, demo, and roadmap narratives. Verification focuses on link integrity, missing-work scans, and the existing unit test baseline.

**Tech Stack:** Markdown, Mermaid, GitHub README rendering, Python unittest, existing Flask / Agent / pandas / Plotly project context.

---

## Scope And File Structure

This plan implements the approved design in `docs/superpowers/specs/2026-05-25-github-portfolio-packaging-design.md`.

**Modify:**
- `README.md` - Chinese-first GitHub portfolio gateway.

**Create:**
- `docs/case-study.md` - Project story and 0-to-1 reasoning.
- `docs/prd.md` - Standard product requirements document.
- `docs/competitive-analysis.md` - Product comparison and positioning.
- `docs/ai-product-thinking.md` - AI delivery thinking and reliability tradeoffs.
- `docs/architecture.md` - Engineering architecture and module boundaries.
- `docs/demo-guide.md` - Interview demo script and recommended questions.
- `docs/roadmap.md` - Completed capabilities, current limits, and iteration plan.

**Do not modify in this implementation unless verification exposes a direct documentation bug:**
- `README_EN.md`
- `agent/`
- `api/`
- `data/`
- `Function/`
- `templates/`
- `static/`

**Relevant existing assets:**
- `Images/Banner.png`
- `Images/Data_query.png`
- `Images/Data_preview.png`
- `Images/Auto_generated_image.png`
- `Images/Output.png`
- `Images/MCP1.png`
- `uploads/测试数据.xlsx`

---

### Task 1: Reposition README As The GitHub Portfolio Entry

**Files:**
- Modify: `README.md`
- Reference: `docs/superpowers/specs/2026-05-25-github-portfolio-packaging-design.md`

- [ ] **Step 1: Review the approved design and current README**

Run:

```powershell
Get-Content -Raw -Encoding UTF8 docs\superpowers\specs\2026-05-25-github-portfolio-packaging-design.md
Get-Content -Raw -Encoding UTF8 README.md
```

Expected: the spec describes the portfolio packaging target; the current README is feature-oriented and should be condensed into a stronger portfolio gateway.

- [ ] **Step 2: Replace README with a Chinese-first portfolio structure**

Use `apply_patch` to rewrite `README.md` with this exact section order:

```markdown
# InsightPilot｜AI 数据洞察 Agent 作品集项目

<p align="center">
  <img src="./Images/Banner.png" alt="InsightPilot Banner" width="100%" />
</p>

<p align="right"><a href="./README_EN.md">English</a></p>

[badges]

> 一个面向业务数据分析场景的 AI Data Agent 原型。项目重点不是做一个聊天框，而是把“业务人员从数据到洞察”的链路拆成可追踪、可解释、可交付的 AI 工作流。

## 这个项目展示什么能力
## 项目故事：从业务查数断点出发
## 核心体验
## Demo 与阅读路径
## 功能地图
## AI 落地设计
## 工程架构概览
## 快速开始
## 模型配置
## 当前边界
## 项目结构
## License
```

Required content:
- Keep the existing badge set.
- Keep the existing banner and screenshots.
- Link these documents from the `Demo 与阅读路径` section:
  - `docs/case-study.md`
  - `docs/prd.md`
  - `docs/competitive-analysis.md`
  - `docs/ai-product-thinking.md`
  - `docs/architecture.md`
  - `docs/demo-guide.md`
  - `docs/roadmap.md`
- Use the project positioning sentence from the approved design.
- Replace “为什么适合作为 AI 产品经理作品集” with a broader “能力展示” framing:
  - AI 应用落地能力
  - 从 0 到 1 推进能力
  - 产品思考
  - 工程理解
  - 数据产品理解
- Keep quick-start commands functionally equivalent to the current README.

- [ ] **Step 3: Verify README references and images**

Run:

```powershell
$required = @(
  'docs/case-study.md',
  'docs/prd.md',
  'docs/competitive-analysis.md',
  'docs/ai-product-thinking.md',
  'docs/architecture.md',
  'docs/demo-guide.md',
  'docs/roadmap.md',
  'Images/Banner.png',
  'Images/Data_query.png',
  'Images/Data_preview.png',
  'Images/Auto_generated_image.png',
  'Images/Output.png',
  'Images/MCP1.png'
)
$required | ForEach-Object { if (!(Test-Path $_)) { Write-Output "MISSING $_" } }
```

Expected for this task: image paths exist; docs paths may be reported missing until later tasks create them. Do not commit until the planned docs are created or adjust the verification expectation in the final task.

- [ ] **Step 4: Commit README change after all docs it links to exist**

Do not commit Task 1 alone if README links to files that do not exist yet. Commit it together with the first batch of created docs in Task 2, or defer until Task 5.

---

### Task 2: Add Project Story And PRD

**Files:**
- Create: `docs/case-study.md`
- Create: `docs/prd.md`
- Modify: `README.md` if cross-links need small adjustments

- [ ] **Step 1: Create `docs/case-study.md`**

Use `apply_patch` to add `docs/case-study.md` with this exact structure:

```markdown
# InsightPilot 项目故事

## 一句话概述
## 问题起点
## 为什么不是直接做一个聊天框
## 解决方案拆解
## MVP 边界
## 关键迭代
## 我的产品判断
## 这个项目体现的能力
```

Required content:
- Describe the user problem as “业务人员有数据、有问题，但卡在字段理解、SQL、图表选择和结论整理”。
- State that the project is a personal prototype, not a packaged enterprise BI product.
- Explain the workflow as: 数据接入 -> Schema 理解 -> SQL / 工具调用 -> 图表 -> 洞察 -> 导出。
- Explain why the MVP excludes permissions, collaboration, and enterprise governance.
- Mention existing iterations: SSE feedback, model configuration, knowledge base, MCP, Dashboard, export.

- [ ] **Step 2: Create `docs/prd.md`**

Use `apply_patch` to add `docs/prd.md` with this exact structure:

```markdown
# InsightPilot PRD

## 1. 背景
## 2. 目标用户
## 3. 核心场景
## 4. 产品目标
## 5. MVP 范围
## 6. 用户旅程
## 7. 功能需求
## 8. 非目标
## 9. 成功指标
## 10. 风险与假设
```

Required content:
- In `目标用户`, include:
  - 产品经理
  - 运营
  - 市场
  - 商业分析人员
  - 初级分析人员或实习生
- In `功能需求`, include a P0 / P1 / P2 table:
  - P0: 文件上传、数据预览、自然语言问答、schema 读取、SQL 查询、图表生成、洞察总结
  - P1: 多数据源、知识库、导出、Dashboard、斜杠命令、token 用量展示
  - P2: 指标模板、SQL 预览确认、评估集、反馈机制、cohort / funnel / retention 分析
- In `成功指标`, include:
  - 首次完成分析时间
  - SQL 执行成功率
  - 图表采纳率
  - 导出使用率
  - 反馈提交率
- In `风险与假设`, include:
  - SQL 幻觉
  - 字段语义误解
  - 模型成本
  - 数据隐私
  - 演示稳定性

- [ ] **Step 3: Verify the two docs are linked and renderable**

Run:

```powershell
Test-Path docs\case-study.md
Test-Path docs\prd.md
rg -n "case-study|prd|项目故事|PRD|MVP|成功指标|风险" README.md docs\case-study.md docs\prd.md
```

Expected:
- Both `Test-Path` calls print `True`.
- `rg` output shows README links and document headings.

- [ ] **Step 4: Commit Task 2**

Run:

```powershell
git add README.md docs\case-study.md docs\prd.md
git commit -m "docs: add portfolio story and PRD"
```

Expected: commit succeeds and includes README plus the two new docs.

---

### Task 3: Add Competitive Analysis And AI Product Thinking

**Files:**
- Create: `docs/competitive-analysis.md`
- Create: `docs/ai-product-thinking.md`
- Modify: `README.md` if cross-links need small adjustments

- [ ] **Step 1: Re-check official competitor sources before writing**

Use only official product or documentation pages for current claims:

```text
ChatGPT Data Analysis: https://help.openai.com/en/articles/8437071-data-analysis-with-chatgpt
Power BI Copilot: https://learn.microsoft.com/en-us/power-bi/create-reports/copilot-introduction
Tableau Pulse: https://www.salesforce.com/analytics/tableau/pulse/
Databricks Genie: https://docs.databricks.com/aws/en/genie-ui/genie
Rows AI: https://rows.com/ai
ThoughtSpot: https://www.thoughtspot.com/
```

Expected: use these sources for positioning-level comparison only; do not copy long passages.

- [ ] **Step 2: Create `docs/competitive-analysis.md`**

Use `apply_patch` to add `docs/competitive-analysis.md` with this exact structure:

```markdown
# InsightPilot 竞品分析

## 分析目的
## 对比对象
## 核心对比表
## 竞品观察
## InsightPilot 的定位
## 差异化机会
## 当前局限
## 对后续迭代的启发
## 参考来源
```

Required content:
- `核心对比表` columns:
  - 产品
  - 目标用户
  - 数据接入
  - 自然语言分析
  - 可解释性
  - 交付物
  - 主要优势
  - 主要局限
- Compare at least:
  - ChatGPT Data Analysis
  - Power BI Copilot
  - Tableau Pulse
  - Databricks Genie
  - InsightPilot
- Include the conclusion:
  - InsightPilot 不正面竞争企业级 BI。
  - InsightPilot 更适合表达轻量分析闭环、Agent 工作流和个人从 0 到 1 的能力。
  - InsightPilot 的局限是语义层、权限治理、企业集成和规模化评估不足。
- Add `参考来源` with the official URLs above.

- [ ] **Step 3: Create `docs/ai-product-thinking.md`**

Use `apply_patch` to add `docs/ai-product-thinking.md` with this exact structure:

```markdown
# AI 落地思考

## 核心观点
## 为什么不能只做聊天框
## Agent 工作流设计
## Schema 约束与 SQL 幻觉
## 可解释过程反馈
## 输出工具确认流
## 评估体系设计
## 成本与上下文管理
## 失败兜底
## 后续优化方向
```

Required content:
- Include this workflow:

```mermaid
flowchart LR
  A[用户问题] --> B[读取 Schema]
  B --> C[选择工具]
  C --> D[执行 SQL 或分析算法]
  D --> E[生成图表]
  E --> F[总结洞察]
  F --> G[导出或生成看板]
```

- Explain why `get_schema` must happen before SQL generation.
- Explain why `/ppt`, `/report`, `/export`, `/dashboard` use outline-and-confirm flows.
- Include an evaluation matrix with rows:
  - SQL 正确性
  - 图表匹配度
  - 洞察质量
  - 工具调用成功率
  - 用户信任
- Tie token usage to `LLM/model_capabilities.py` and UI token bar behavior.

- [ ] **Step 4: Verify Task 3 docs**

Run:

```powershell
Test-Path docs\competitive-analysis.md
Test-Path docs\ai-product-thinking.md
rg -n "ChatGPT|Power BI|Tableau|Databricks|Schema|SQL 幻觉|确认流|评估" docs\competitive-analysis.md docs\ai-product-thinking.md README.md
```

Expected:
- Both `Test-Path` calls print `True`.
- `rg` output shows competitor names and AI delivery sections.

- [ ] **Step 5: Commit Task 3**

Run:

```powershell
git add README.md docs\competitive-analysis.md docs\ai-product-thinking.md
git commit -m "docs: add competitive and AI product analysis"
```

Expected: commit succeeds and includes the two new docs plus any README link adjustment.

---

### Task 4: Add Architecture, Demo Guide, And Roadmap

**Files:**
- Create: `docs/architecture.md`
- Create: `docs/demo-guide.md`
- Create: `docs/roadmap.md`
- Modify: `README.md` if cross-links need small adjustments

- [ ] **Step 1: Create `docs/architecture.md`**

Use `apply_patch` to add `docs/architecture.md` with this exact structure:

```markdown
# InsightPilot 工程架构说明

## 架构目标
## 总体架构
## 后端 API 层
## Agent 编排层
## 数据源层
## 分析与图表层
## 知识库与 MCP 扩展
## 输出层
## 前端交互层
## 工程边界与可扩展点
```

Required content:
- Include a Mermaid architecture diagram with these nodes:
  - Frontend
  - Flask API
  - BusinessAgent
  - Tools
  - DataSource
  - Chart Generation
  - Knowledge Base
  - MCP Manager
  - Output Export
- Reference concrete files:
  - `api/chat.py`
  - `agent/agent.py`
  - `agent/tools_schema.py`
  - `agent/tools_data.py`
  - `agent/tools_export.py`
  - `data/connector.py`
  - `Function/Knowledge/knowledge_base.py`
  - `Function/Output/`
  - `static/js/agent_chat.js`

- [ ] **Step 2: Create `docs/demo-guide.md`**

Use `apply_patch` to add `docs/demo-guide.md` with this exact structure:

```markdown
# InsightPilot 面试演示指南

## 演示目标
## 准备环境
## 推荐数据
## 10 分钟演示路径
## 推荐问题
## 讲述要点
## 常见失败处理
```

Required content:
- Use `uploads/测试数据.xlsx` as the first demo dataset.
- Include these commands:

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

- Include this URL:

```text
http://127.0.0.1:5001
```

- Include these recommended questions:
  - 各品类销售额是多少？
  - 最近 12 个月销售趋势如何？
  - 哪些客户贡献了最多收入？
  - /chart 各地区业绩对比柱状图
  - /data 查看数据概况和分布
  - /dashboard 生成销售分析看板
- Include a `常见失败处理` section for:
  - 未配置模型
  - 数据上传失败
  - SQL 执行失败
  - 图表没有生成
  - 导出失败

- [ ] **Step 3: Create `docs/roadmap.md`**

Use `apply_patch` to add `docs/roadmap.md` with this exact structure:

```markdown
# InsightPilot Roadmap

## 已完成能力
## 当前限制
## 近期优先级
## 中期迭代
## 长期方向
## 为什么这样排序
```

Required content:
- `已完成能力` must mention:
  - 多数据源
  - 自然语言分析
  - Agent 工具调用
  - 图表生成
  - 知识库
  - MCP
  - Dashboard
  - Excel / Word / PPT 导出
- `近期优先级`:
  - README 和产品文档完善
  - Demo 路径稳定
  - GitHub About / topics 设置建议
- `中期迭代`:
  - Prompt / SQL / 图表推荐评估集
  - 用户反馈机制
  - SQL 预览确认
  - 指标模板
- `长期方向`:
  - 轻量 BI Agent
  - 企业语义层
  - 自动洞察订阅

- [ ] **Step 4: Verify Task 4 docs**

Run:

```powershell
Test-Path docs\architecture.md
Test-Path docs\demo-guide.md
Test-Path docs\roadmap.md
rg -n "api/chat.py|agent/agent.py|uploads/测试数据.xlsx|127.0.0.1:5001|Roadmap|MCP|Dashboard" docs\architecture.md docs\demo-guide.md docs\roadmap.md README.md
```

Expected:
- All `Test-Path` calls print `True`.
- `rg` output shows architecture references, demo data, local URL, and roadmap sections.

- [ ] **Step 5: Commit Task 4**

Run:

```powershell
git add README.md docs\architecture.md docs\demo-guide.md docs\roadmap.md
git commit -m "docs: add architecture demo guide and roadmap"
```

Expected: commit succeeds and includes the three new docs plus any README link adjustment.

---

### Task 5: Final Documentation QA And Repository Polish

**Files:**
- Modify: `README.md`
- Modify: `docs/case-study.md`
- Modify: `docs/prd.md`
- Modify: `docs/competitive-analysis.md`
- Modify: `docs/ai-product-thinking.md`
- Modify: `docs/architecture.md`
- Modify: `docs/demo-guide.md`
- Modify: `docs/roadmap.md`

- [ ] **Step 1: Verify all planned files exist**

Run:

```powershell
$files = @(
  'README.md',
  'docs/case-study.md',
  'docs/prd.md',
  'docs/competitive-analysis.md',
  'docs/ai-product-thinking.md',
  'docs/architecture.md',
  'docs/demo-guide.md',
  'docs/roadmap.md'
)
$files | ForEach-Object { if (!(Test-Path $_)) { throw "Missing $_" } }
```

Expected: command exits successfully with no thrown error.

- [ ] **Step 2: Run missing-work marker scan**

Run:

```powershell
$patterns = @(('TO'+'DO'),('TB'+'D'),('FIX'+'ME'),('待'+'定'),('占'+'位'),('place'+'holder'))
$files = @('README.md') + (Get-ChildItem docs -Filter *.md -File | ForEach-Object { $_.FullName })
foreach ($pattern in $patterns) {
  Select-String -Path $files -Pattern $pattern -SimpleMatch
}
```

Expected: no output. If output appears, replace the incomplete marker with final prose.

- [ ] **Step 3: Verify README links to every major doc**

Run:

```powershell
rg -n "docs/case-study.md|docs/prd.md|docs/competitive-analysis.md|docs/ai-product-thinking.md|docs/architecture.md|docs/demo-guide.md|docs/roadmap.md" README.md
```

Expected: output contains all seven documentation links.

- [ ] **Step 4: Verify image references still exist**

Run:

```powershell
$images = @(
  'Images/Banner.png',
  'Images/Data_query.png',
  'Images/Data_preview.png',
  'Images/Auto_generated_image.png',
  'Images/Output.png',
  'Images/MCP1.png'
)
$images | ForEach-Object { if (!(Test-Path $_)) { throw "Missing image $_" } }
```

Expected: command exits successfully with no thrown error.

- [ ] **Step 5: Run existing unit test baseline**

Run:

```powershell
python -m unittest tests.test_model_capabilities -v
```

Expected:

```text
Ran 4 tests

OK
```

- [ ] **Step 6: Note full test-suite dependency limitation**

Run:

```powershell
python -m unittest discover -v
```

Expected in the current unprepared environment: this may fail if Flask and runtime dependencies are not installed. If it fails with `ModuleNotFoundError: No module named 'flask'`, do not treat that as a documentation regression; mention it in the final execution summary.

- [ ] **Step 7: Final diff review**

Run:

```powershell
git diff -- README.md docs
git status --short
```

Expected:
- Diff only touches README and documentation files listed in this plan.
- No product code changes appear.

- [ ] **Step 8: Commit final polish if needed**

If Task 5 made any edits after the earlier commits, run:

```powershell
git add README.md docs
git commit -m "docs: polish portfolio documentation"
```

Expected: commit succeeds. If Task 5 made no edits, skip this commit.

---

## Final Acceptance Criteria

- `README.md` reads as a Chinese-first portfolio gateway, not only a feature manual.
- `README.md` links to all seven planned documentation files.
- `docs/case-study.md` explains the project story and 0-to-1 reasoning.
- `docs/prd.md` contains background, users, scenarios, MVP, requirements, metrics, and risks.
- `docs/competitive-analysis.md` compares InsightPilot with official-source-backed competitor references.
- `docs/ai-product-thinking.md` explains Agent workflow, SQL reliability, explainability, confirmation flows, evaluation, cost, and fallback thinking.
- `docs/architecture.md` references concrete local modules and explains system boundaries.
- `docs/demo-guide.md` gives a stable 10-minute Chinese interview demo path using `uploads/测试数据.xlsx`.
- `docs/roadmap.md` separates completed capabilities, current limits, near-term work, mid-term work, and long-term direction.
- Existing focused unit tests still pass with `python -m unittest tests.test_model_capabilities -v`.
- Product code remains unchanged unless a direct documentation correctness issue requires a tiny path or text fix.

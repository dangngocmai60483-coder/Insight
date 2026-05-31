# InsightPilot Agent Eval

This folder contains a lightweight MVP evaluation set for the InsightPilot data-analysis agent.

## What It Measures

The v0 evaluation uses three core metrics:

| Metric | Target | Meaning |
|---|---:|---|
| 工具调用命中率 | >= 85% | Whether the agent called the expected tools for each task. |
| SQL 执行成功率 | >= 90% | Whether SQL-bearing tool calls executed successfully. |
| 端到端任务完成率 | >= 75% | Whether the expected tool flow completed without runtime errors or chart mismatch. |

The 30-case set covers:

| Category | Cases |
|---|---:|
| data_overview | 6 |
| sql_query | 6 |
| chart_generation | 6 |
| clustering | 6 |
| export_task | 6 |

## Run

Use the project virtual environment for real agent runs:

```powershell
.venv\Scripts\python.exe evals\run_agent_eval.py --model mimo-v2.5-pro
```

Use dry-run mode to validate the case set without calling the model:

```powershell
python evals\run_agent_eval.py --dry-run
```

Run one case:

```powershell
.venv\Scripts\python.exe evals\run_agent_eval.py --case-id sql_001 --model mimo-v2.5-pro
```

## Baseline Run

| Metric | Result | Target | Status |
|---|---:|---:|---|
| 工具调用命中率 | 87.1% | 85.0% | PASS |
| SQL 执行成功率 | 100.0% | 90.0% | PASS |
| 端到端任务完成率 | 83.3% | 75.0% | PASS |

Known weak spot: export tasks scored much lower than other categories. In the latest run, several export cases failed because the model API returned connection errors before the agent could emit the expected proposal tool calls.

Generated run artifacts are written to `evals/results/` and ignored by git.

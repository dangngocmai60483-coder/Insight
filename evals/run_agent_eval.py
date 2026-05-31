"""Run the 30-case InsightPilot Agent evaluation set.

Examples:
    python evals/run_agent_eval.py --dry-run
    python evals/run_agent_eval.py --limit 3
    python evals/run_agent_eval.py --case-id sql_001
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from evals.agent_eval import (  # noqa: E402
    compute_summary,
    load_eval_cases,
    render_markdown_report,
    resolve_model_name,
    score_case,
)


class InstrumentedBusinessAgent:  # late-bound wrapper to avoid importing app code in dry runs
    def __new__(cls, *args, **kwargs):
        from agent.agent import BusinessAgent

        class _Instrumented(BusinessAgent):
            def __init__(self, *inner_args, **inner_kwargs):
                super().__init__(*inner_args, **inner_kwargs)
                self.eval_trace: Dict[str, Any] = {
                    "tool_calls": [],
                    "errors": [],
                    "usage": [],
                    "text": "",
                }

            def _record(self, name: str, args: Dict[str, Any], result: Any,
                        success: bool, sql_success: Optional[bool] = None,
                        chart_type: Optional[str] = None,
                        chart_types: Optional[List[str]] = None) -> Any:
                record = {
                    "name": name,
                    "args": args,
                    "success": success,
                    "sql_success": sql_success,
                }
                if chart_type:
                    record["chart_type"] = chart_type
                if chart_types:
                    record["chart_types"] = chart_types
                self.eval_trace["tool_calls"].append(record)
                return result

            def _tool_query_knowledge(self, question: str) -> str:
                result = super()._tool_query_knowledge(question)
                return self._record(
                    "query_knowledge",
                    {"question": question},
                    result,
                    not _looks_failed(result),
                )

            def _tool_get_schema(self) -> str:
                result = super()._tool_get_schema()
                return self._record("get_schema", {}, result, not _looks_failed(result))

            def _tool_query_data(self, sql: str) -> str:
                result = super()._tool_query_data(sql)
                sql_ok = not str(result).startswith("SQL Error:")
                return self._record(
                    "query_data",
                    {"sql": sql},
                    result,
                    sql_ok and not _looks_failed(result),
                    sql_success=sql_ok,
                )

            def _tool_create_analysis_table(self, sql: str, table_name: str = "analysis_data") -> str:
                result = super()._tool_create_analysis_table(sql, table_name)
                sql_ok = not str(result).startswith("Error building analysis table:")
                return self._record(
                    "create_analysis_table",
                    {"sql": sql, "table_name": table_name},
                    result,
                    sql_ok and not _looks_failed(result),
                    sql_success=sql_ok,
                )

            def _tool_run_analysis(self, analysis_name: str, sql: str, target_column: str,
                                   groupby_column: str = "", n_deciles: int = 10) -> str:
                result = super()._tool_run_analysis(
                    analysis_name, sql, target_column, groupby_column, n_deciles
                )
                sql_ok = "SQL Error" not in str(result)
                success = sql_ok and not _looks_failed(result)
                return self._record(
                    "run_analysis",
                    {
                        "analysis_name": analysis_name,
                        "sql": sql,
                        "target_column": target_column,
                        "groupby_column": groupby_column,
                        "n_deciles": n_deciles,
                    },
                    result,
                    success,
                    sql_success=sql_ok,
                )

            def _tool_generate_chart(self, chart_type: str, sql: str,
                                     field_mapping: dict, title: str = "") -> dict:
                result = super()._tool_generate_chart(chart_type, sql, field_mapping, title)
                sql_ok = "error" not in result or not str(result.get("error", "")).startswith("Data query failed")
                success = "html" in result and bool(result.get("html"))
                return self._record(
                    "generate_chart",
                    {
                        "chart_type": chart_type,
                        "sql": sql,
                        "field_mapping": field_mapping,
                        "title": title,
                    },
                    result,
                    success,
                    sql_success=sql_ok,
                    chart_type=chart_type,
                )

            def _tool_profile_data(self, table_name: str = "", columns: list = None) -> dict:
                result = super()._tool_profile_data(table_name, columns)
                success = not _looks_failed(result.get("text", ""))
                return self._record(
                    "profile_data",
                    {"table_name": table_name, "columns": columns or []},
                    result,
                    success,
                )

            def _tool_clean_data(self, *inner_args, **inner_kwargs) -> str:
                result = super()._tool_clean_data(*inner_args, **inner_kwargs)
                return self._record("clean_data", inner_kwargs, result, not _looks_failed(result))

            def _tool_propose_excel_export(self, tables: list, filename: str = "",
                                           summary: str = "") -> dict:
                result = super()._tool_propose_excel_export(tables, filename, summary)
                return self._record(
                    "propose_excel_export",
                    {"tables": tables, "filename": filename, "summary": summary},
                    result,
                    bool(result.get("tables")),
                )

            def _tool_propose_report_outline(self, title: str, sections: list) -> dict:
                result = super()._tool_propose_report_outline(title, sections)
                return self._record(
                    "propose_report_outline",
                    {"title": title, "sections": sections},
                    result,
                    bool(result.get("sections")),
                )

            def _tool_propose_ppt_outline(self, title: str, slides: list) -> dict:
                result = super()._tool_propose_ppt_outline(title, slides)
                return self._record(
                    "propose_ppt_outline",
                    {"title": title, "slides": slides},
                    result,
                    bool(result.get("slides")),
                )

            def _tool_propose_dashboard_outline(self, name: str, widgets: list) -> dict:
                result = super()._tool_propose_dashboard_outline(name, widgets)
                chart_types = [
                    str(widget.get("chart_type"))
                    for widget in widgets
                    if isinstance(widget, dict) and widget.get("chart_type")
                ]
                return self._record(
                    "propose_dashboard_outline",
                    {"name": name, "widgets": widgets},
                    result,
                    bool(result.get("widgets")),
                    chart_types=chart_types,
                )

        return _Instrumented(*args, **kwargs)


def run_eval_case(
    case: Dict[str, Any],
    data_file: Path,
    provider: Optional[str],
    model_override: Optional[str],
) -> Dict[str, Any]:
    from data.connector import ExcelDataSource
    from LLM.llm_config_manager import get_config_manager, get_llm_client

    manager = get_config_manager()
    selected_provider = provider or manager.get_default_provider()
    if not selected_provider:
        raise RuntimeError("No enabled LLM provider configured.")
    cfg = manager.get_config(selected_provider)
    if not cfg:
        raise RuntimeError(f"LLM provider not found: {selected_provider}")

    data_source = ExcelDataSource(str(data_file), data_file.name)
    agent = InstrumentedBusinessAgent(
        client=get_llm_client(selected_provider),
        model=resolve_model_name(cfg.model, model_override),
        data_source=data_source,
        enable_thinking=cfg.enable_thinking,
        thinking_budget=cfg.thinking_budget,
        max_output_tokens=cfg.max_output_tokens,
        chart_store={},
        session_chart_ids=[],
        color_scheme="mckinsey",
        session_id=f"eval_{case['id']}",
    )

    text_parts: List[str] = []
    start = time.monotonic()
    try:
        for event in agent.run(
            case["question"],
            history=[],
            command=case.get("command", ""),
        ):
            etype = event.get("type")
            if etype == "text":
                text_parts.append(event.get("content", ""))
            elif etype == "usage":
                agent.eval_trace["usage"].append(event)
            elif etype == "error":
                agent.eval_trace["errors"].append(event.get("message", "unknown error"))
    except Exception as exc:
        agent.eval_trace["errors"].append(str(exc))

    agent.eval_trace["text"] = "\n".join(text_parts)
    agent.eval_trace["elapsed_seconds"] = round(time.monotonic() - start, 2)
    return {
        "case": case,
        "trace": agent.eval_trace,
        "score": score_case(case, agent.eval_trace),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--cases", type=Path, default=Path("evals/agent_eval_cases.json"))
    parser.add_argument("--data-file", type=Path, default=None)
    parser.add_argument("--provider", default=None)
    parser.add_argument("--model", default=None)
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--case-id", default=None)
    parser.add_argument("--output-dir", type=Path, default=Path("evals/results"))
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    cases = load_eval_cases(args.cases)
    if args.case_id:
        cases = [case for case in cases if case["id"] == args.case_id]
        if not cases:
            raise SystemExit(f"Unknown case id: {args.case_id}")
    if args.limit:
        cases = cases[:args.limit]

    if args.dry_run:
        print(f"Loaded {len(cases)} eval cases.")
        category_counts: Dict[str, int] = {}
        for case in cases:
            category_counts[case["category"]] = category_counts.get(case["category"], 0) + 1
        print(json.dumps(category_counts, ensure_ascii=False, indent=2))
        return 0

    data_file = args.data_file or _default_data_file()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    results: List[Dict[str, Any]] = []
    scores: List[Dict[str, Any]] = []
    for index, case in enumerate(cases, 1):
        print(f"[{index}/{len(cases)}] {case['id']} {case['question']}")
        result = run_eval_case(case, data_file, args.provider, args.model)
        results.append(result)
        scores.append(result["score"])
        print(
            "  tools="
            f"{result['score']['tool_hits']}/{result['score']['expected_tool_count']} "
            "sql="
            f"{result['score']['sql_success_count']}/{result['score']['sql_call_count']} "
            f"e2e={result['score']['auto_end_to_end_completed']}"
        )

    summary = compute_summary(scores)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    json_path = args.output_dir / f"agent_eval_{stamp}.json"
    md_path = args.output_dir / f"agent_eval_{stamp}.md"

    payload = {
        "summary": summary,
        "scores": scores,
        "results": results,
    }
    json_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    md_path.write_text(render_markdown_report(summary, scores), encoding="utf-8")

    print("\nSummary")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    print(f"\nWrote {json_path}")
    print(f"Wrote {md_path}")
    return 0 if all(summary["thresholds_passed"].values()) else 1


def _default_data_file() -> Path:
    matches = sorted((ROOT / "uploads").glob("*.xlsx"))
    if not matches:
        raise RuntimeError("No .xlsx file found under uploads/.")
    return matches[0]


def _looks_failed(value: Any) -> bool:
    text = str(value)
    failed_markers = [
        "SQL Error",
        "Error ",
        " error",
        " failed",
        "Failed",
        "No data source",
        "cannot",
        "不可",
        "失败",
        "错误",
        "未找到",
    ]
    return any(marker in text for marker in failed_markers)


if __name__ == "__main__":
    raise SystemExit(main())

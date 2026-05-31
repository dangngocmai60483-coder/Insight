"""Metrics and reporting helpers for the InsightPilot Agent eval set."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional


DEFAULT_THRESHOLDS = {
    "tool_call_hit_rate": 0.85,
    "sql_execution_success_rate": 0.90,
    "end_to_end_completion_rate": 0.75,
}


def load_eval_cases(path: Optional[Path] = None) -> List[Dict[str, Any]]:
    """Load and validate the fixed business-question eval cases."""
    case_path = path or Path(__file__).with_name("agent_eval_cases.json")
    cases = json.loads(case_path.read_text(encoding="utf-8"))
    if not isinstance(cases, list):
        raise ValueError("Eval cases must be a JSON list.")
    for index, case in enumerate(cases, 1):
        for key in ("id", "category", "question", "expected_tools"):
            if key not in case:
                raise ValueError(f"Case #{index} missing required key: {key}")
        if not isinstance(case["expected_tools"], list) or not case["expected_tools"]:
            raise ValueError(f"Case {case['id']} must define non-empty expected_tools.")
    return cases


def score_case(case: Dict[str, Any], trace: Dict[str, Any]) -> Dict[str, Any]:
    """Score one agent run against one eval case."""
    tool_calls = trace.get("tool_calls", [])
    actual_tools = [call.get("name", "") for call in tool_calls]
    expected_tools = case.get("expected_tools", [])

    tool_hits = sum(1 for tool in expected_tools if tool in actual_tools)

    sql_calls = [
        call for call in tool_calls
        if call.get("sql_success") is not None
    ]
    sql_success_count = sum(1 for call in sql_calls if call.get("sql_success") is True)

    expected_chart_types = case.get("expected_chart_types") or []
    chart_matched = None
    actual_chart_types = _extract_chart_types(tool_calls)
    if expected_chart_types:
        chart_matched = any(
            chart_type in expected_chart_types
            for chart_type in actual_chart_types
        )

    errors = trace.get("errors", [])
    expected_tools_completed = tool_hits == len(expected_tools)
    sql_ok = sql_success_count == len(sql_calls)
    chart_ok = chart_matched is not False
    auto_e2e = expected_tools_completed and sql_ok and chart_ok and not errors

    return {
        "case_id": case["id"],
        "category": case.get("category", "uncategorized"),
        "question": case.get("question", ""),
        "command": case.get("command", ""),
        "expected_tools": expected_tools,
        "actual_tools": actual_tools,
        "tool_hits": tool_hits,
        "expected_tool_count": len(expected_tools),
        "sql_success_count": sql_success_count,
        "sql_call_count": len(sql_calls),
        "expected_chart_types": expected_chart_types,
        "actual_chart_types": actual_chart_types,
        "chart_matched": chart_matched,
        "auto_end_to_end_completed": auto_e2e,
        "errors": errors,
        "failure_tags": _failure_tags(case, actual_tools, sql_calls, chart_matched, errors),
    }


def compute_summary(
    case_scores: Iterable[Dict[str, Any]],
    thresholds: Optional[Dict[str, float]] = None,
) -> Dict[str, Any]:
    """Aggregate per-case scores into the three MVP metrics."""
    scores = list(case_scores)
    thresholds = thresholds or DEFAULT_THRESHOLDS

    expected_tool_total = sum(score["expected_tool_count"] for score in scores)
    tool_hit_total = sum(score["tool_hits"] for score in scores)

    sql_call_total = sum(score["sql_call_count"] for score in scores)
    sql_success_total = sum(score["sql_success_count"] for score in scores)

    completed_total = sum(1 for score in scores if score["auto_end_to_end_completed"])

    tool_rate = _safe_rate(tool_hit_total, expected_tool_total)
    sql_rate = _safe_rate(sql_success_total, sql_call_total)
    e2e_rate = _safe_rate(completed_total, len(scores))

    summary = {
        "case_count": len(scores),
        "tool_call_hit_rate": tool_rate,
        "sql_execution_success_rate": sql_rate,
        "end_to_end_completion_rate": e2e_rate,
        "thresholds": thresholds,
        "thresholds_passed": {
            "tool_call_hit_rate": tool_rate >= thresholds["tool_call_hit_rate"],
            "sql_execution_success_rate": sql_rate >= thresholds["sql_execution_success_rate"],
            "end_to_end_completion_rate": e2e_rate >= thresholds["end_to_end_completion_rate"],
        },
        "totals": {
            "tool_hits": tool_hit_total,
            "expected_tools": expected_tool_total,
            "sql_successes": sql_success_total,
            "sql_calls": sql_call_total,
            "completed_cases": completed_total,
        },
        "by_category": _summarize_by_category(scores),
    }
    return summary


def render_markdown_report(summary: Dict[str, Any], case_scores: List[Dict[str, Any]]) -> str:
    """Render a compact human-readable eval report."""
    lines = [
        "# InsightPilot Agent Eval Report",
        "",
        "## Summary",
        "",
        "| Metric | Result | Target | Pass |",
        "|---|---:|---:|---|",
    ]
    metric_labels = {
        "tool_call_hit_rate": "工具调用命中率",
        "sql_execution_success_rate": "SQL 执行成功率",
        "end_to_end_completion_rate": "端到端任务完成率（自动口径）",
    }
    for key, label in metric_labels.items():
        result = _pct(summary[key])
        target = _pct(summary["thresholds"][key])
        passed = "PASS" if summary["thresholds_passed"][key] else "FAIL"
        lines.append(f"| {label} | {result} | {target} | {passed} |")

    lines.extend([
        "",
        "## Category Breakdown",
        "",
        "| Category | Cases | Tool Hit | SQL Success | E2E Completion |",
        "|---|---:|---:|---:|---:|",
    ])
    for category, stats in summary["by_category"].items():
        lines.append(
            f"| {category} | {stats['case_count']} | "
            f"{_pct(stats['tool_call_hit_rate'])} | "
            f"{_pct(stats['sql_execution_success_rate'])} | "
            f"{_pct(stats['end_to_end_completion_rate'])} |"
        )

    lines.extend([
        "",
        "## Cases",
        "",
        "| Case | Category | Tools | SQL | Chart | E2E | Failure Tags |",
        "|---|---|---:|---:|---|---|---|",
    ])
    for score in case_scores:
        tools = f"{score['tool_hits']}/{score['expected_tool_count']}"
        sql = (
            f"{score['sql_success_count']}/{score['sql_call_count']}"
            if score["sql_call_count"]
            else "-"
        )
        chart = "-"
        if score["chart_matched"] is not None:
            chart = "PASS" if score["chart_matched"] else "FAIL"
        e2e = "PASS" if score["auto_end_to_end_completed"] else "FAIL"
        tags = ", ".join(score["failure_tags"]) or "-"
        lines.append(
            f"| {score['case_id']} | {score['category']} | {tools} | "
            f"{sql} | {chart} | {e2e} | {tags} |"
        )

    return "\n".join(lines) + "\n"


def resolve_model_name(configured_model: str, override: Optional[str] = None) -> str:
    """Return the model id to use for an eval run without mutating saved config."""
    clean_override = (override or "").strip()
    return clean_override or configured_model


def _extract_chart_types(tool_calls: List[Dict[str, Any]]) -> List[str]:
    chart_types: List[str] = []
    for call in tool_calls:
        if call.get("chart_type"):
            chart_types.append(call["chart_type"])
        for chart_type in call.get("chart_types", []) or []:
            chart_types.append(chart_type)
    return chart_types


def _failure_tags(
    case: Dict[str, Any],
    actual_tools: List[str],
    sql_calls: List[Dict[str, Any]],
    chart_matched: Optional[bool],
    errors: List[str],
) -> List[str]:
    tags: List[str] = []
    missing_tools = [
        tool for tool in case.get("expected_tools", [])
        if tool not in actual_tools
    ]
    if missing_tools:
        tags.append("missing_tool:" + ",".join(missing_tools))
    if any(call.get("sql_success") is False for call in sql_calls):
        tags.append("sql_failed")
    if chart_matched is False:
        tags.append("chart_mismatch")
    if errors:
        tags.append("runtime_error")
    return tags


def _summarize_by_category(scores: List[Dict[str, Any]]) -> Dict[str, Dict[str, Any]]:
    result: Dict[str, Dict[str, Any]] = {}
    categories = sorted({score.get("category", "uncategorized") for score in scores})
    for category in categories:
        subset = [
            score for score in scores
            if score.get("category", "uncategorized") == category
        ]
        expected_tool_total = sum(score["expected_tool_count"] for score in subset)
        tool_hit_total = sum(score["tool_hits"] for score in subset)
        sql_call_total = sum(score["sql_call_count"] for score in subset)
        sql_success_total = sum(score["sql_success_count"] for score in subset)
        completed_total = sum(1 for score in subset if score["auto_end_to_end_completed"])
        result[category] = {
            "case_count": len(subset),
            "tool_call_hit_rate": _safe_rate(tool_hit_total, expected_tool_total),
            "sql_execution_success_rate": _safe_rate(sql_success_total, sql_call_total),
            "end_to_end_completion_rate": _safe_rate(completed_total, len(subset)),
        }
    return result


def _safe_rate(numerator: int, denominator: int) -> float:
    if denominator == 0:
        return 1.0
    return round(numerator / denominator, 4)


def _pct(value: float) -> str:
    return f"{value * 100:.1f}%"

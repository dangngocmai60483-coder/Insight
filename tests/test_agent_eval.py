import json
from pathlib import Path

from evals.agent_eval import (
    DEFAULT_THRESHOLDS,
    compute_summary,
    load_eval_cases,
    resolve_model_name,
    score_case,
)


def test_eval_case_set_has_30_business_questions_across_required_categories():
    cases = load_eval_cases()

    assert len(cases) == 30

    counts = {}
    for case in cases:
        counts[case["category"]] = counts.get(case["category"], 0) + 1
        assert case["id"]
        assert case["question"]
        assert case["expected_tools"]

    assert counts == {
        "data_overview": 6,
        "sql_query": 6,
        "chart_generation": 6,
        "clustering": 6,
        "export_task": 6,
    }


def test_thresholds_match_mvp_eval_targets():
    assert DEFAULT_THRESHOLDS == {
        "tool_call_hit_rate": 0.85,
        "sql_execution_success_rate": 0.90,
        "end_to_end_completion_rate": 0.75,
    }


def test_score_case_tracks_tool_hits_sql_success_and_chart_match():
    case = {
        "id": "chart_001",
        "category": "chart_generation",
        "expected_tools": ["get_schema", "generate_chart"],
        "expected_chart_types": ["Bar_Chart"],
    }
    trace = {
        "tool_calls": [
            {"name": "get_schema", "success": True},
            {
                "name": "generate_chart",
                "success": True,
                "sql_success": True,
                "chart_type": "Bar_Chart",
            },
        ],
        "errors": [],
        "text": "已生成图表并解释主要结论。",
    }

    score = score_case(case, trace)

    assert score["tool_hits"] == 2
    assert score["expected_tool_count"] == 2
    assert score["sql_success_count"] == 1
    assert score["sql_call_count"] == 1
    assert score["chart_matched"] is True
    assert score["auto_end_to_end_completed"] is True


def test_compute_summary_aggregates_rates_and_threshold_status():
    case_scores = [
        {
            "case_id": "a",
            "tool_hits": 2,
            "expected_tool_count": 2,
            "sql_success_count": 1,
            "sql_call_count": 1,
            "auto_end_to_end_completed": True,
        },
        {
            "case_id": "b",
            "tool_hits": 1,
            "expected_tool_count": 2,
            "sql_success_count": 0,
            "sql_call_count": 1,
            "auto_end_to_end_completed": False,
        },
    ]

    summary = compute_summary(case_scores)

    assert summary["tool_call_hit_rate"] == 0.75
    assert summary["sql_execution_success_rate"] == 0.5
    assert summary["end_to_end_completion_rate"] == 0.5
    assert summary["thresholds_passed"] == {
        "tool_call_hit_rate": False,
        "sql_execution_success_rate": False,
        "end_to_end_completion_rate": False,
    }


def test_eval_cases_file_is_valid_json():
    data = json.loads(Path("evals/agent_eval_cases.json").read_text(encoding="utf-8"))

    assert isinstance(data, list)
    assert len(data) == 30


def test_model_override_can_be_used_without_changing_saved_config():
    assert resolve_model_name("MiMo-V2.5-Pro", "mimo-v2.5-pro") == "mimo-v2.5-pro"
    assert resolve_model_name("MiMo-V2.5-Pro", "") == "MiMo-V2.5-Pro"

"""Model token capability presets used by the settings UI and backend fallbacks."""
from __future__ import annotations

from typing import Any, Dict


MODEL_CAPABILITIES: Dict[str, Dict[str, Any]] = {
    "mimo-v2.5-pro": {
        "context_window": 1_048_576,
        "max_output_tokens": 16_384,
        "model_max_output_tokens": 131_072,
    },
    "deepseek-chat": {
        "context_window": 64_000,
        "max_output_tokens": 8_192,
        "model_max_output_tokens": 8_192,
    },
    "gpt-4o-mini": {
        "context_window": 128_000,
        "max_output_tokens": 16_384,
        "model_max_output_tokens": 16_384,
    },
    "gpt-4o": {
        "context_window": 128_000,
        "max_output_tokens": 16_384,
        "model_max_output_tokens": 16_384,
    },
    "claude-3-5-haiku-20241022": {
        "context_window": 200_000,
        "max_output_tokens": 8_192,
        "model_max_output_tokens": 8_192,
    },
    "claude-3-5-sonnet-20240620": {
        "context_window": 200_000,
        "max_output_tokens": 8_192,
        "model_max_output_tokens": 8_192,
    },
}


def normalize_model_name(model_name: str | None) -> str:
    return (model_name or "").strip().lower()


def infer_model_limits(model_name: str | None) -> Dict[str, Any]:
    """Return recommended limits for a model, or an empty dict if unknown."""
    return dict(MODEL_CAPABILITIES.get(normalize_model_name(model_name), {}))

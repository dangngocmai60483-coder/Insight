import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from LLM.model_capabilities import infer_model_limits


class ModelCapabilitiesTest(unittest.TestCase):
    def test_infers_mimo_limits_with_recommended_default_output(self):
        limits = infer_model_limits("MiMo-V2.5-Pro")

        self.assertEqual(limits["context_window"], 1_048_576)
        self.assertEqual(limits["max_output_tokens"], 16_384)
        self.assertEqual(limits["model_max_output_tokens"], 131_072)

    def test_infers_deepseek_chat_limits(self):
        limits = infer_model_limits("deepseek-chat")

        self.assertEqual(limits["context_window"], 64_000)
        self.assertEqual(limits["max_output_tokens"], 8_192)

    def test_unknown_model_returns_empty_limits(self):
        self.assertEqual(infer_model_limits("unknown-model"), {})

    def test_config_manager_uses_inferred_limits_when_not_overridden(self):
        from LLM import llm_config_manager as manager_module

        old_config_file = manager_module.LLM_CONFIG_FILE
        try:
            with TemporaryDirectory() as tmp:
                manager_module.LLM_CONFIG_FILE = Path(tmp) / "llm_config.json"
                manager = manager_module.LLMConfigManager(load_from_env=False)

                self.assertTrue(
                    manager.set_config("deepseek", "sk-test", model="mimo-v2.5-pro")
                )

                config = manager.get_config("deepseek")
                self.assertEqual(config.context_window, 1_048_576)
                self.assertEqual(config.max_output_tokens, 16_384)
        finally:
            manager_module.LLM_CONFIG_FILE = old_config_file


if __name__ == "__main__":
    unittest.main()

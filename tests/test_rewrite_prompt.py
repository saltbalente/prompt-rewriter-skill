import json
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "rewrite_prompt.py"


class RewritePromptCliTests(unittest.TestCase):
    def run_cli(self, *args, stdin_text=None):
        command = [sys.executable, str(SCRIPT), *args]
        return subprocess.run(
            command,
            input=stdin_text,
            text=True,
            capture_output=True,
            cwd=ROOT,
        )

    def test_positional_input_produces_structured_text_sections(self):
        result = self.run_cli(
            "quiero un prompt para vender mi app de reservas a restaurantes"
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Intent:", result.stdout)
        self.assertIn("Improved Prompt:", result.stdout)
        self.assertIn("restaurantes", result.stdout.lower())

    def test_stdin_input_is_accepted(self):
        result = self.run_cli(
            "--mode",
            "rewrite",
            stdin_text="hazme un prompt para mejorar un anuncio de facebook",
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Improved Prompt:", result.stdout)
        self.assertIn("facebook", result.stdout.lower())

    def test_summarize_mode_is_reported_in_output(self):
        result = self.run_cli(
            "--mode",
            "summarize",
            "Necesito un prompt largo para explicar una idea de negocio con detalles repetidos y objetivos poco claros.",
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Mode: summarize", result.stdout)

    def test_default_language_preserves_spanish_when_input_is_spanish(self):
        result = self.run_cli(
            "Necesito un prompt para redactar una propuesta comercial elegante y clara."
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Language: es", result.stdout)

    def test_json_mode_returns_stable_contract(self):
        result = self.run_cli(
            "--json",
            "--mode",
            "rewrite",
            "Make this prompt better for a technical investor pitch deck.",
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["mode"], "rewrite")
        self.assertEqual(payload["language"], "en")
        self.assertIn("intent", payload)
        self.assertIn("improved_prompt", payload)
        self.assertIn("optional_variants", payload)
        self.assertIn("missing_details", payload)
        self.assertIsInstance(payload["optional_variants"], list)
        self.assertIsInstance(payload["missing_details"], list)

    def test_missing_details_are_reported_for_under_specifed_prompt(self):
        result = self.run_cli("haz un prompt")

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Missing Details:", result.stdout)
        self.assertIn("objetivo", result.stdout.lower())

    def test_short_english_prompt_stays_in_english(self):
        result = self.run_cli("Fix this")

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Language: en", result.stdout)
        self.assertIn("Correct and improve", result.stdout)

    def test_empty_stdin_exits_with_error(self):
        result = self.run_cli(stdin_text="")

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("No prompt text provided.", result.stderr)


if __name__ == "__main__":
    unittest.main()

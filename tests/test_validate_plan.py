import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills" / "hook-to-reel" / "scripts"))

from validate_plan import validate


def load_example() -> dict:
    return json.loads((ROOT / "examples" / "ai-tool-reel.json").read_text())


class ValidatePlanTest(unittest.TestCase):
    def test_example_plan_is_valid(self) -> None:
        self.assertEqual(validate(load_example()), [])

    def test_long_hook_is_rejected(self) -> None:
        plan = load_example()
        plan["hooks"][0] = " ".join(["word"] * 20)
        self.assertTrue(any("Hook" in e for e in validate(plan)))

    def test_missing_cta_is_rejected(self) -> None:
        plan = load_example()
        plan["cta"] = ""
        self.assertTrue(any("cta" in e for e in validate(plan)))

    def test_scene_over_six_seconds_is_rejected(self) -> None:
        plan = copy.deepcopy(load_example())
        plan["scenes"][1]["end"] = 14
        self.assertTrue(any("6 seconds" in e for e in validate(plan)))

    def test_ai_prompt_must_be_vertical(self) -> None:
        plan = copy.deepcopy(load_example())
        plan["scenes"][0]["ai_prompt"] = "A seller at a desk, wide shot."
        self.assertTrue(any("9:16" in e for e in validate(plan)))


if __name__ == "__main__":
    unittest.main()

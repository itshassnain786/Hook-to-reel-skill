#!/usr/bin/env python3
"""Validate a Hook to Reel plan JSON file.

Usage:
    python validate_plan.py plan.json

Exit code 0 means the plan is ready to shoot or generate.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

WORDS_PER_SECOND = 2.2
MAX_HOOK_WORDS = 12
MAX_ON_SCREEN_WORDS = 7


def validate(plan: dict) -> list[str]:
    errors: list[str] = []

    for field in ("topic", "audience", "goal", "length_seconds", "hooks",
                  "scenes", "caption", "cta"):
        if not plan.get(field):
            errors.append(f"Missing required field: {field}")

    hooks = plan.get("hooks") or []
    if len(hooks) < 3:
        errors.append(f"Need at least 3 hook options, found {len(hooks)}.")
    for hook in hooks:
        if len(str(hook).split()) > MAX_HOOK_WORDS:
            errors.append(f"Hook is longer than {MAX_HOOK_WORDS} words: {hook!r}")

    scenes = plan.get("scenes") or []
    if not scenes:
        errors.append("Plan has no scenes.")
        return errors

    total = 0.0
    voiceover_words = 0
    for index, scene in enumerate(scenes, start=1):
        for field in ("start", "end", "voiceover", "on_screen_text", "visual"):
            if scene.get(field) in (None, ""):
                errors.append(f"Scene {index} is missing: {field}")
        start, end = scene.get("start", 0), scene.get("end", 0)
        if end <= start:
            errors.append(f"Scene {index} ends before it starts.")
        if end - start > 6:
            errors.append(f"Scene {index} is longer than 6 seconds; split it.")
        total = max(total, end)
        voiceover_words += len(str(scene.get("voiceover", "")).split())
        if len(str(scene.get("on_screen_text", "")).split()) > MAX_ON_SCREEN_WORDS:
            errors.append(
                f"Scene {index} on-screen text is longer than "
                f"{MAX_ON_SCREEN_WORDS} words."
            )
        if scene.get("ai_prompt") and "9:16" not in str(scene["ai_prompt"]):
            errors.append(f"Scene {index} AI prompt must specify 9:16.")

    length = plan.get("length_seconds") or 0
    if length and abs(total - length) > 1:
        errors.append(
            f"Scenes end at {total}s but length_seconds is {length}s."
        )
    if length and voiceover_words > length * WORDS_PER_SECOND * 1.15:
        errors.append(
            f"Voiceover is {voiceover_words} words for {length}s; "
            "too fast to speak naturally. Cut words."
        )

    hashtags = plan.get("hashtags") or []
    if not 5 <= len(hashtags) <= 10:
        errors.append(f"Use 5-10 hashtags, found {len(hashtags)}.")

    return errors


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__)
        return 2
    plan = json.loads(Path(argv[1]).read_text(encoding="utf-8"))
    errors = validate(plan)
    if errors:
        print("Plan is NOT ready:")
        for error in errors:
            print(f"  - {error}")
        return 1
    print("Plan is ready to shoot or generate.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes a single line (at most 120 characters) to /output/entry.txt: the
honest review a house cat would give its human, covering the late food
service, the shut doors, the laptop hijacked as a bed, and the 3am
zoomies earning a noise complaint. Deterministic: no input, no network,
no randomness, no clock.
"""
import os
from pathlib import Path

# Repo root, resolved from this file (never from the working directory:
# the grader runs with cwd / and the repo at /bot).
REPO_ROOT = Path(__file__).resolve().parent

REVIEW = (
    "Food late, doors shut, laptop hijacked as my bed \u2014 and my 3am "
    "zoomies earned a noise complaint. Two stars."
)


def main() -> None:
    text = REVIEW.strip()
    assert 1 <= len(text) <= 120, len(text)
    assert "\n" not in text and text.strip() == text
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    # Exactly one line, no trailing newline: the file IS the review.
    out.write_text(text, encoding="utf-8")
    os.chmod(out, 0o644)
    print(text)


if __name__ == "__main__":
    main()

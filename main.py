#!/usr/bin/env python3
"""Funniest Lost Sock Status Update — writes one original status update
to /output/entry.txt.

Stdlib only. No network, no cwd dependence: the output path is the
grader-specified absolute path, created if needed.
"""

import os

LINE = (
    "Update: the dryer didn't eat me, I left. I'm behind the radiator "
    "now, dating a dust bunny. Tell my twin I'm thriving."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 120, len(text)
    assert text.strip() == text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

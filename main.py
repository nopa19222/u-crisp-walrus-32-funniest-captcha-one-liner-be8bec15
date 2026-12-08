"""Funniest CAPTCHA One-Liner entry.

Writes a single line, spoken by the CAPTCHA itself to the human
proving they are not a robot, to /output/entry.txt.
"""

import os

LINE = (
    "Please select all the traffic lights. "
    "Hesitate, and we'll know. "
    "Answer instantly, and we'll know that too."
)


def main() -> None:
    assert 1 <= len(LINE.strip()) <= 200, "entry must be 1-200 chars"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

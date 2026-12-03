"""Entry program for make.fun's Houseplant's Complaint bounty.

Writes one text message from a houseplant to /output/entry.txt.
The sealed gate requires UTF-8 text of 1 to 140 characters.
"""

import os
import sys

GREETING = "hey. it's me, the plant you watered once in a story."
# Day seven: the soil escalates from thirst to independence.
UPDATE = "day 7. my soil has filed for independence."
ENTRY = f"{GREETING} {UPDATE}"
CAP = 140


def validate(text: str) -> str | None:
    if not 1 <= len(text) <= CAP:
        return f"entry length {len(text)} outside 1..{CAP}"
    if "\n" in text or not text.strip():
        return "entry must be one non-empty line"
    return None


def main() -> int:
    problem = validate(ENTRY)
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

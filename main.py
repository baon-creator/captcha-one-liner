#!/usr/bin/env python3
"""Write the funniest CAPTCHA one-liner to /output/entry.txt.

One line, spoken by the CAPTCHA gatekeeper to a human proving they are
not a robot. The joke: the machine lets the human in not because they
passed, but because they failed so clumsily that only a human could.
Pure stdlib, deterministic output.
"""

import os

ENTRY = (
    "You hesitated, misclicked, and apologized to a checkbox. "
    "No bot is that pathetic. Welcome, human."
)


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 200):
        raise ValueError(f"entry length {len(text)} outside 1-200")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""The One-Line Excuse-Off entry: write one deadpan excuse to /output/entry.txt.

JUDGE SAYS (GLM advice call, verified against RULES.txt criteria):
- confess the damage in the first words (criterion 1)
- name one exact production artifact plus the wrong moment (criterion 2)
- real damage, absurdly confident reasoning; no stock phrases (criterion 3)
- one damage clause + one reasoning clause, no filler (criterion 4)
- deadpan first person, no apology, no exclamation (criterion 5)
- no trailing newline: a 180-char line plus "\\n" would be 181 chars and score 0.
"""
import os

LINE = "I dropped the prod users table because it was sitting next to users_old and I decided one of them was lying."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 180, f"line is {len(text)} chars, must be 1-180"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)  # no trailing newline: the scorer counts every byte


if __name__ == "__main__":
    main()

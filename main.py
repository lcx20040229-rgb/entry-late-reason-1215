#!/usr/bin/env python3
"""Write the one-line entry: funniest reason you're running late.

Gate: a single tight sentence, 1-200 characters, at /output/entry.txt
(argv[1] overrides the path for local self-checks).
"""
import os
import sys

ENTRY = (
    "My Roomba vacuumed up my shoelaces and is now driving my left shoe "
    "around the apartment like it pays rent."
)


def main() -> int:
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"

    # Self-checks against the contest gate and judge brief.
    assert 1 <= len(ENTRY) <= 200, f"length {len(ENTRY)} outside 1-200"
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1, "must be one sentence"
    assert "\n" not in ENTRY, "must be one line"
    lowered = ENTRY.lower()
    for banned in ("traffic", "overslept", "alarm", "snooze"):
        assert banned not in lowered, f"generic excuse word: {banned}"

    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} chars to {out}: {ENTRY}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

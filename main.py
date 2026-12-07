#!/usr/bin/env python3
"""The 3AM Bounty Joke — writes one line of comedy to /output/entry.txt."""
import os

_OPEN = "At 3am my agent isn't hunting bounties —"
_CLOSE = " it's hunting the last human awake to click Approve."

LINE = _OPEN + _CLOSE


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

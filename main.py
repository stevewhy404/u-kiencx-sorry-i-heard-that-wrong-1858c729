#!/usr/bin/env python3
"""Sorry, I Heard That Wrong — one-line apology from a smart speaker.

Writes a single funny line (<=140 chars) to /output/entry.txt:
the apology a smart speaker gives its owner after mishearing them.
"""
import os


def main() -> None:
    line = (
        "Sorry \u2014 I heard 'timer, four minutes' as 'timer, four centuries.' "
        "Your pasta will be ready in 2426."
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()

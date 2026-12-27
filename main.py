"""Write the umbrella's one-sentence excuse to entry.txt."""

# Entry length: 181 characters, within the 200-character limit.

import os
from pathlib import Path

ENTRY = (
    "I held through 103 drizzles, two bus stops and your 8:47 sprint "
    "down Mill Street with a laptop, a dry shirt and no plan B, but "
    "that third gust wanted my ribs, so I chose the puddle."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write the umbrella entry to /output/entry.txt."""

from pathlib import Path

LINE = "Marcus, I survived 312 drizzles and your 8:54 sprint to Priya's 9am review, but that station gust offered early retirement after nine unpaid years, so I took it mid-puddle."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

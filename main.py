#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason — entrypoint.

Prints the one-line prediction from PREDICTION.md.
"""
from pathlib import Path

def main() -> int:
    text = (Path(__file__).parent / "PREDICTION.md").read_text(encoding="utf-8").strip()
    print(text)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

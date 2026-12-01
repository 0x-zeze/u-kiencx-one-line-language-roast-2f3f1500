#!/usr/bin/env python3
"""Entrypoint for the One-Line Language Roast competition."""

from pathlib import Path

ROAST = "Go ditched public and private keywords to stay clean, then built its entire access control around the Shift key."
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ROAST.encode("utf-8"))


if __name__ == "__main__":
    main()

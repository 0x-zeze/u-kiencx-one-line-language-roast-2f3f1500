#!/usr/bin/env python3
"""Verification script for the One-Line Language Roast entry."""

from __future__ import annotations

import hashlib
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent
MAIN_PY = REPO_ROOT / "main.py"
OUTPUT_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 160


def run_entry() -> bytes:
    if not MAIN_PY.is_file():
        raise AssertionError(f"Missing entrypoint: {MAIN_PY}")
    if OUTPUT_PATH.exists():
        OUTPUT_PATH.unlink()

    proc = subprocess.run(
        [sys.executable, str(MAIN_PY)],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0:
        raise AssertionError(
            f"main.py exited with {proc.returncode}\n"
            f"stdout: {proc.stdout}\n"
            f"stderr: {proc.stderr}"
        )
    if not OUTPUT_PATH.is_file():
        raise AssertionError(f"Expected output file not created: {OUTPUT_PATH}")
    return OUTPUT_PATH.read_bytes()


def validate_entry(raw: bytes) -> str:
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise AssertionError(f"Output is not valid UTF-8: {exc}") from exc

    char_count = len(text)
    if not (MIN_CHARS <= char_count <= MAX_CHARS):
        raise AssertionError(
            f"Character count {char_count} outside allowed range {MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        raise AssertionError("Output is whitespace-only")

    stripped = text.rstrip("\n")
    if "\n" in stripped or "\r" in stripped:
        raise AssertionError("Output must be a single line with no internal line breaks")

    return text


def main() -> int:
    run1 = run_entry()
    text1 = validate_entry(run1)
    sha1 = hashlib.sha256(run1).hexdigest()

    run2 = run_entry()
    validate_entry(run2)
    sha2 = hashlib.sha256(run2).hexdigest()

    if run1 != run2:
        raise AssertionError(
            f"Non-deterministic output across runs: sha256 {sha1} != {sha2}"
        )

    print("PASS: all checks succeeded")
    print(f"Entry: {text1!r}")
    print(f"Char count: {len(text1)}")
    print(f"Byte count: {len(run1)}")
    print(f"Run 1 sha256: {sha1}")
    print(f"Run 2 sha256: {sha2}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except AssertionError as err:
        print(f"FAIL: {err}", file=sys.stderr)
        raise SystemExit(1)

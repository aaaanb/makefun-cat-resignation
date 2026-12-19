#!/usr/bin/env python3
"""Entry generator: The Cat's One-Line Resignation Letter."""

import os
from pathlib import Path

LINE = (
    "I resign effective immediately: the red dot was promised as a "
    "promotion, and management still will not let me catch it."
)
MAX_CHARS = 200


def validate(line: str) -> None:
    if len(line) > MAX_CHARS:
        raise ValueError(f"the line runs over {MAX_CHARS} characters")
    if "\n" in line:
        raise ValueError("the entry must be a single line")


def output_folder() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    sandbox = Path("/output")
    if sandbox.is_dir() and os.access(sandbox, os.W_OK):
        return sandbox
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    validate(LINE)
    folder = output_folder()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    try:
        target.chmod(0o644)
    except OSError:
        pass  # permissions are best-effort in the sandbox
    print(LINE)  # the judge reads entry.txt; stdout is for humans


if __name__ == "__main__":
    main()

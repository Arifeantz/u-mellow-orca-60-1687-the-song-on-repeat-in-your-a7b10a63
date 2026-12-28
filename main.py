#!/usr/bin/env python3
"""Write the one-line entry for the song-on-repeat bounty."""

import os
from pathlib import Path

ENTRY = (
    "'Holocene' by Bon Iver, four winters on the 5:40 train: "
    "I replay the falsetto cracking on 'miles' because feeling small "
    "was easier than admitting Dad wasn't calling back."
)


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured).expanduser() if configured else Path("/output")


def main() -> None:
    assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY
    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

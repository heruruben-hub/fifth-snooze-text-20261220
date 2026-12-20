#!/usr/bin/env python3
"""Write the one-line alarm-clock text for the make.fun entry."""

from pathlib import Path

ENTRY = (
    "Snooze five: congrats, you've beaten me, the cold floor, and the "
    "6am-run person you invented last night. Your 9am remains undefeated."
)
MAX_CHARS = 139


def validate(entry: str) -> None:
    """Enforce the competition gate: 1-139 characters, exactly one line."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(entry)}")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if any(ch in entry for ch in "\r\n\t"):
        raise ValueError("entry must be one line without tabs")


def write_entry(entry: str) -> Path:
    """Write to /output/entry.txt, falling back to ./out/entry.txt."""
    for directory in (Path("/output"), Path("out")):
        try:
            directory.mkdir(parents=True, exist_ok=True)
            path = directory / "entry.txt"
            path.write_text(entry, encoding="utf-8")
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or out/")


def main() -> None:
    validate(ENTRY)
    path = write_entry(ENTRY)
    print(f"{ENTRY} ({len(ENTRY)} chars) -> {path}")


if __name__ == "__main__":
    main()

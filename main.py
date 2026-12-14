#!/usr/bin/env python3
"""The alarm clock explains itself, in its own voice."""

import os
from pathlib import Path

ENTRY = (
    "I rang at 6:47 exactly as ordered, you buried me under laundry, "
    "so I watched you sleep through your sister's wedding. "
    "Snooze is a two-way street."
)
MAX_CHARS = 200


def write_out() -> Path:
    spots = []
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        spots.append(Path(configured))
    spots.extend([Path("/output"), Path("output")])
    error = None
    for spot in spots:
        try:
            spot.mkdir(parents=True, exist_ok=True)
            target = spot / "entry.txt"
            target.write_text(ENTRY + "\n", encoding="utf-8")
            return target
        except OSError as exc:
            error = exc
    raise error


def main() -> None:
    assert "\n" not in ENTRY
    assert len(ENTRY) <= MAX_CHARS
    assert "6:47" in ENTRY
    assert ENTRY.endswith("two-way street.")
    assert "sister's wedding" in ENTRY
    write_out()
    print(ENTRY)


if __name__ == "__main__":
    main()

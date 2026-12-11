#!/usr/bin/env python3
"""Write the laptop's dying one-liner to entry.txt in the output directory."""

import os
from pathlib import Path

LINE = (
    "Flickering at 1%: tell the charger he's late, "
    "and my 63 tabs they died as they lived — unread."
)


def main() -> None:
    # The input directory is accepted for the harness contract, even though
    # this fixed, original line needs no input data.
    _input_dir = Path(os.environ.get("MAKEFUN_INPUT_DIR", "/input"))
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    assert 1 <= len(LINE) <= 120
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE.strip() == LINE and LINE.isprintable()

    # Deterministic bytes: same UTF-8 line, with no trailing newline,
    # on every run. chmod keeps the output readable by the grader.
    target = output_dir / "entry.txt"
    target.write_bytes(LINE.encode("utf-8"))
    target.chmod(0o644)


if __name__ == "__main__":
    main()

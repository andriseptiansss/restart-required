"""Restart required, honest answer in one line. Gate: 199 chars max."""

import os
from pathlib import Path

TEXT = "Restart now? 40 unsaved tabs, meeting in 6 minutes. yeah, this felt like the moment."
GATE_CHARS = 199


def main() -> None:
    size = len(TEXT)
    if size > GATE_CHARS:
        raise SystemExit(f"entry {size} chars, gate {GATE_CHARS}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)
    print(f"({size} of {GATE_CHARS} chars)")


if __name__ == "__main__":
    main()

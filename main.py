#!/usr/bin/env python3
"""Honest restart-required popup, one line, gate 1-199 chars.

The popup knows exactly how bad its timing is. 40 tabs, meeting soon.
"perfect timing" felt like a caption, swapped it for the popup
actually admitting it picked this moment on purpose.
"""
import os
from pathlib import Path

POPUP = "Restart now? 40 unsaved tabs, meeting in 6 minutes. yeah, this felt like the moment."
LIMIT = 199


def main() -> None:
    assert 1 <= len(POPUP) <= LIMIT
    assert POPUP == POPUP.strip() and "\n" not in POPUP
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(POPUP, encoding="utf-8")
    print(f"{POPUP} [{len(POPUP)}/{LIMIT}]")


if __name__ == "__main__":
    main()

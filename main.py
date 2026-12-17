#!/usr/bin/env python3
"""One line: just one more dependency.

Writes a single dependency confession to /output/entry.txt.
Standard library only; no input is read, no network is used.
"""

import os
from pathlib import Path

LINE = (
    "I hired you as an intern to hold one config file, and now you cc "
    "the whole company on every email and call it synergy."
)


def main() -> None:
    # One message, one file: the judge reads exactly this line, nothing else.
    # The intern angle is the joke: a dependency that does one tiny job
    # but acts important by cc'ing everyone, like an intern padding a CV.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = LINE
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars, must be 1-200"
    assert text == text.strip(), "line must be a single trimmed line"
    assert "\n" not in text, "line must be one line"
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()

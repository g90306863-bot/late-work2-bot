"""One line, the funniest excuse for being late to work; writes entry.txt to MAKEFUN_OUTPUT_DIR or /output."""

import os
from pathlib import Path


# The one-line excuse submitted to the make.fun entry.
ENTRY = "The lobby kiosk asked if I was arriving or leaving. I tapped 'leaving' and spent ten minutes proving I was at work."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

"""Write the one-line entry for make.fun: The Meeting That Should Have Been One Line.

Pure standard library. Writes a single sentence to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output when the variable is unset). Output is byte-identical on repeat runs.
"""

import os
from pathlib import Path

LINE = "We spent an hour deciding nothing, then scheduled another meeting to decide when to decide."
# Entry is 91 characters, inside the competition gate of 1-200 characters.


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

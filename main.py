"""Write the entry line for make.fun's "Call the Bitcoin number" bounty.

One number for Bitcoin's week: $43,800, with three tests of $41,000
behind it — buyers stepped in faster each time: 11 minutes, then 6, then
2. Bitcoin fell below $41,000 on 5 December, so the call is anchored on
the level the market actually defended — and on the shrinking response
times, 11 minutes, then 6, then 2, which say the buyers are getting
faster, not weaker. The program writes the line to
entry.txt under the output directory and nothing else, so two runs leave
byte-identical files. Standard library only, no network.
"""

import os
import sys
from pathlib import Path

LINE = "Bitcoin closes the week at $43,800 — it has tested $41,000 three times this week, and buyers stepped in faster each time: 11 minutes, then 6, then 2."


def write_entry() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = output_dir / "entry.txt"
    if not 1 <= len(LINE) <= 280:
        sys.exit("line must be 1 to 280 characters")
    if LINE.strip() == "":
        sys.exit("line must not be only whitespace")
    output_dir.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    return target


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {written} ({len(LINE)} characters)")

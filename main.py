"""SOL Tomorrow: The Sharpest Call Wins — v2 entry.

Writes a one-shot Solana price call for 6 December 2026 to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os
from pathlib import Path

# The call: a tight range, a real driver, a checkable invalidation.
CALL = (
    "SOL closes tomorrow near $60-$62: after yesterday's 16% flush to $52 "
    "wiped out leveraged longs and reset funding, dip buyers defend the $55 "
    "base while shorts cover into the broken $60 level. "
    "A close below $54 invalidates the call."
)


def output_path() -> Path:
    """Resolve the entry file location from the environment."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def main() -> None:
    # Mirror the competition gate: entry must be 1-300 UTF-8 characters.
    if not 1 <= len(CALL) <= 300 or not CALL.strip():
        raise SystemExit("call fails the 1-300 character gate")
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(CALL, encoding="utf-8")


if __name__ == "__main__":
    main()

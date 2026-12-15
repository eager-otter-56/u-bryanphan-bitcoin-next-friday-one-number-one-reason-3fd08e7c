"""Stop-Loss Cascade — Bitcoin Next Friday: One Number, One Reason entry.

Writes one exact BTC price call for next Friday, with one concrete reason,
to ``entry.txt`` in the output directory.

Design decisions:
- No trailing newline. The gate allows 1-160 characters and an exact tie
  on judge win rate goes to the smaller text in bytes, so a newline would
  cost a byte for nothing.
- The text is written as pre-encoded UTF-8 bytes in binary mode. The entry
  is pure ASCII (108 chars = 108 bytes), and writing bytes keeps the output
  identical regardless of locale encoding or newline translation, which
  matters because the program is run twice and must produce the same bytes.
- The output directory comes from MAKEFUN_OUTPUT_DIR, falling back to
  /output when the variable is unset or empty, and is created if missing.
"""

import os
from pathlib import Path

TEXT = (
    "$42,150 on Friday as five red days trigger systematic stop-loss "
    "cascades through thin pre-holiday bid depth."
)
ENTRY_BYTES = TEXT.encode("utf-8")

# Gate guard: fail loudly rather than submit an invalid entry if the text
# is ever edited past the 1-160 character limit.
assert TEXT.strip() and 1 <= len(TEXT) <= 160, f"entry is {len(TEXT)} chars"


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_bytes(ENTRY_BYTES)


if __name__ == "__main__":
    main()

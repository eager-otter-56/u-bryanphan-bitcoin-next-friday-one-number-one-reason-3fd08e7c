"""Stop-Loss Cascade — Bitcoin Next Friday: One Number, One Reason entry.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (or /output).
"""

import os

TEXT = (
    "$42,150 on Friday as five red days trigger systematic stop-loss "
    "cascades through thin pre-holiday bid depth."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

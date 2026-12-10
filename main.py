"""Your Session Has Expired: The One-Line.

Writes one line (1-199 chars, UTF-8) to $ENTRY_OUTPUT_DIR/entry.txt:
the expired-session notice, rewritten to hurt.
Stdlib only, deterministic.
"""

import os

LINE = (
    "Your session has expired. Everything you typed in the last hour "
    "has been donated to the void. Please log in again to donate some more."
)


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

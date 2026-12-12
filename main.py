"""One-line excuse: it works on my machine.

Writes the single entry line (<=200 characters) to /output/entry.txt.
"""

import os

LINE = (
    "It works on my machine — mine has the secret env var, a cache from "
    "March, a config I hand-edited and never committed, and a timezone "
    "that lies to the database; yours dared to be a clean install."
)


def main() -> None:
    """Create /output if needed and write LINE plus a trailing newline."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

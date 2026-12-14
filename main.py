"""Write the one-line oversleeping excuse to /output/entry.txt.

Stdlib only. When /output cannot be created (local run outside the
grading sandbox), falls back to ./output/entry.txt next to this file.
"""

import os

ENTRY = (
    "My alarm was my boss calling; I woke, mumbled 'you're breaking up,' "
    "hung up, and slept till nine."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        local_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(local_dir, exist_ok=True)
        path = os.path.join(local_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()

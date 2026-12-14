# SPDX-License-Identifier: MIT
"""Write the one-line overslept excuse entry."""

import os

LINE = (
    "My alarm was my boss calling; I woke, mumbled 'you're breaking up,' "
    "hung up, and slept till nine."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        target = "output/entry.txt"
    with open(target, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    print(f"Wrote {len(LINE)} characters to {target}")


if __name__ == "__main__":
    main()

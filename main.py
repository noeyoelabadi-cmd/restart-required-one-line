#!/usr/bin/env python3
"""Write the one-line entry for the restart-required popup bounty."""

import os

LINE = (
    "Restart required. Silent all weekend, I struck the second your visa "
    "application was one click from submitted — to move the clock two "
    "pixels left."
)


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

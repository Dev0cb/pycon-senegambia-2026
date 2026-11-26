"""Tiny CLI entry-point so `uv run pricing` works in the demo."""

from __future__ import annotations

import sys

from pricing import OrderLine, total_with_discount


def main(argv: list[str] | None = None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    if not args:
        print("Usage: pricing <rate>")
        return 1
    rate = float(args[0])
    lines = [
        OrderLine("T-shirt", 20.0, 2),
        OrderLine("Mug", 8.5, 3),
    ]
    total = total_with_discount(lines, rate)
    print(f"Total after {rate:.0%} discount: {total:.2f} EUR")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

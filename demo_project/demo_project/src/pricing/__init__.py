"""Pricing helpers for the PyCon SeneGambia 2026 demo.

This module is intentionally small: it exposes one business function
(`apply_discount`) used throughout the talk to demonstrate uv, Ruff, ty
and pytest working together.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class OrderLine:
    """A single order line with a unit price and a quantity."""

    label: str
    unit_price: float
    quantity: int

    @property
    def subtotal(self) -> float:
        """Pre-discount subtotal for this line."""
        return self.unit_price * self.quantity


def apply_discount(price: float, rate: float) -> float:
    """Return ``price`` after applying a discount ``rate`` in ``[0, 1]``.

    Raises:
        ValueError: if ``rate`` is outside ``[0, 1]``.
    """
    if not 0.0 <= rate <= 1.0:
        raise ValueError(f"discount rate must be in [0, 1], got {rate!r}")
    return price * (1.0 - rate)


def total_with_discount(lines: list[OrderLine], rate: float) -> float:
    """Sum subtotals of ``lines`` and apply a single discount ``rate``."""
    subtotal = sum(line.subtotal for line in lines)
    return apply_discount(subtotal, rate)

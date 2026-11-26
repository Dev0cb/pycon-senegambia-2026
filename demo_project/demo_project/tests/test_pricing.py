"""Behavioral tests for the pricing helpers."""

from __future__ import annotations

import pytest

from pricing import OrderLine, apply_discount, total_with_discount


def test_apply_discount_simple() -> None:
    assert apply_discount(100.0, 0.10) == pytest.approx(90.0)


def test_apply_discount_zero() -> None:
    assert apply_discount(50.0, 0.0) == 50.0


def test_apply_discount_full() -> None:
    assert apply_discount(50.0, 1.0) == 0.0


def test_apply_discount_rejects_negative_rate() -> None:
    with pytest.raises(ValueError):
        apply_discount(100.0, -0.1)


def test_apply_discount_rejects_rate_above_one() -> None:
    with pytest.raises(ValueError):
        apply_discount(100.0, 1.5)


def test_total_with_discount() -> None:
    lines = [
        OrderLine("Book", 30.0, 2),
        OrderLine("Sticker", 1.5, 4),
    ]
    # subtotal = 60 + 6 = 66, 10% off -> 59.4
    assert total_with_discount(lines, 0.10) == pytest.approx(59.4)

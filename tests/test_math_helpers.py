"""Tests for math_helpers module - only partial coverage."""

from src.utils.math_helpers import clamp, factorial


def test_clamp_within_range():
    assert clamp(5, 0, 10) == 5


def test_clamp_below():
    assert clamp(-1, 0, 10) == 0


def test_factorial_zero():
    assert factorial(0) == 1


def test_factorial_five():
    assert factorial(5) == 120

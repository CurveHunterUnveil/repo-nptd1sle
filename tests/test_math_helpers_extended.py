"""Extended tests for math_helpers module covering untested functions."""

import pytest

from src.utils.math_helpers import (
    fibonacci,
    gcd,
    is_prime,
    lcm,
    lerp,
    mean,
    median,
    standard_deviation,
)


class TestLerp:
    def test_t_zero(self):
        assert lerp(0, 10, 0) == 0

    def test_t_one(self):
        assert lerp(0, 10, 1) == 10

    def test_t_half(self):
        assert lerp(0, 10, 0.5) == 5.0

    def test_negative_range(self):
        assert lerp(-10, 10, 0.5) == 0.0


class TestFibonacci:
    def test_fib_zero(self):
        assert fibonacci(0) == 0

    def test_fib_one(self):
        assert fibonacci(1) == 1

    def test_fib_ten(self):
        assert fibonacci(10) == 55

    def test_fib_negative_raises(self):
        with pytest.raises(ValueError):
            fibonacci(-1)


class TestIsPrime:
    def test_two_is_prime(self):
        assert is_prime(2) is True

    def test_three_is_prime(self):
        assert is_prime(3) is True

    def test_four_not_prime(self):
        assert is_prime(4) is False

    def test_large_prime(self):
        assert is_prime(97) is True

    def test_one_not_prime(self):
        assert is_prime(1) is False

    def test_zero_not_prime(self):
        assert is_prime(0) is False

    def test_negative_not_prime(self):
        assert is_prime(-5) is False

    def test_composite(self):
        assert is_prime(25) is False

    def test_divisible_by_three(self):
        assert is_prime(9) is False


class TestGcd:
    def test_coprime(self):
        assert gcd(7, 13) == 1

    def test_common_factor(self):
        assert gcd(12, 8) == 4

    def test_same_number(self):
        assert gcd(5, 5) == 5

    def test_one_zero(self):
        assert gcd(0, 5) == 5

    def test_both_zero(self):
        assert gcd(0, 0) == 0

    def test_negative_values(self):
        assert gcd(-12, 8) == 4


class TestLcm:
    def test_coprime(self):
        assert lcm(3, 5) == 15

    def test_common_factor(self):
        assert lcm(4, 6) == 12

    def test_one_zero(self):
        assert lcm(0, 5) == 0

    def test_same_number(self):
        assert lcm(7, 7) == 7


class TestMean:
    def test_simple(self):
        assert mean([1, 2, 3, 4, 5]) == 3.0

    def test_single_value(self):
        assert mean([42]) == 42.0

    def test_negative_values(self):
        assert mean([-1, 1]) == 0.0

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="at least one value"):
            mean([])


class TestMedian:
    def test_odd_count(self):
        assert median([3, 1, 2]) == 2

    def test_even_count(self):
        assert median([1, 2, 3, 4]) == 2.5

    def test_single_value(self):
        assert median([5]) == 5

    def test_already_sorted(self):
        assert median([1, 2, 3, 4, 5]) == 3

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="at least one value"):
            median([])


class TestStandardDeviation:
    def test_uniform_values(self):
        assert standard_deviation([5, 5, 5]) == 0.0

    def test_known_result(self):
        result = standard_deviation([2, 4, 4, 4, 5, 5, 7, 9])
        assert abs(result - 2.0) < 0.01

    def test_single_value(self):
        assert standard_deviation([3]) == 0.0

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="at least one value"):
            standard_deviation([])

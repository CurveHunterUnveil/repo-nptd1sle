"""Mathematical utility functions."""

__all__ = [
    "clamp",
    "lerp",
    "factorial",
    "fibonacci",
    "is_prime",
    "gcd",
    "lcm",
    "mean",
    "median",
    "standard_deviation",
]

import math
from collections.abc import Sequence


def clamp(value: float, min_val: float, max_val: float) -> float:
    """Clamp a value between min and max."""
    return max(min_val, min(value, max_val))


def lerp(start: float, end: float, t: float) -> float:
    """Linear interpolation between start and end by factor t."""
    return start + (end - start) * t


def factorial(n: int) -> int:
    """Compute factorial of n."""
    if n < 0:
        raise ValueError("factorial is not defined for negative numbers")
    if n <= 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def fibonacci(n: int) -> int:
    """Return the nth Fibonacci number (0-indexed)."""
    if n < 0:
        raise ValueError("fibonacci is not defined for negative indices")
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def is_prime(n: int) -> bool:
    """Check if n is a prime number."""
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


def gcd(a: int, b: int) -> int:
    """Compute the greatest common divisor."""
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def lcm(a: int, b: int) -> int:
    """Compute the least common multiple."""
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // gcd(a, b)


def mean(numbers: Sequence[float]) -> float:
    """Compute the arithmetic mean."""
    if not numbers:
        raise ValueError("mean requires at least one value")
    return sum(numbers) / len(numbers)


def median(numbers: Sequence[float]) -> float:
    """Compute the median value."""
    if not numbers:
        raise ValueError("median requires at least one value")
    sorted_nums = sorted(numbers)
    n = len(sorted_nums)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_nums[mid - 1] + sorted_nums[mid]) / 2
    return sorted_nums[mid]


def standard_deviation(numbers: Sequence[float]) -> float:
    """Compute the population standard deviation."""
    if not numbers:
        raise ValueError("standard_deviation requires at least one value")
    avg = mean(numbers)
    variance = sum((x - avg) ** 2 for x in numbers) / len(numbers)
    return math.sqrt(variance)

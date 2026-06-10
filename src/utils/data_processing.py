"""Data processing and transformation utilities."""

__all__ = [
    "flatten",
    "chunk",
    "unique",
    "group_by",
    "deep_merge",
    "pick_keys",
    "omit_keys",
    "invert_dict",
]

from collections.abc import Callable, Hashable, Iterable, Sequence
from typing import Any, TypeVar

T = TypeVar("T")
K = TypeVar("K", bound=Hashable)


def flatten(nested: Iterable) -> list:
    """Flatten a nested iterable into a single list."""
    result = []
    for item in nested:
        if isinstance(item, (list, tuple)):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result


def chunk(items: Sequence[T], size: int) -> list[list[T]]:
    """Split a sequence into chunks of given size."""
    if size <= 0:
        raise ValueError("chunk size must be positive")
    return [list(items[i : i + size]) for i in range(0, len(items), size)]


def unique(items: Sequence[T]) -> list[T]:
    """Return unique items preserving order."""
    seen: set = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def group_by(items: Iterable[T], key_func: Callable[[T], K]) -> dict[K, list[T]]:
    """Group items by a key function."""
    groups: dict[K, list[T]] = {}
    for item in items:
        key = key_func(item)
        groups.setdefault(key, []).append(item)
    return groups


def deep_merge(base: dict, override: dict) -> dict:
    """Deep merge two dictionaries. Override values take precedence."""
    result = base.copy()
    for key, value in override.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = deep_merge(result[key], value)
        else:
            result[key] = value
    return result


def pick_keys(d: dict, keys: Iterable[str]) -> dict:
    """Return a new dict with only the specified keys."""
    return {k: d[k] for k in keys if k in d}


def omit_keys(d: dict, keys: Iterable[str]) -> dict:
    """Return a new dict without the specified keys."""
    keys_set = set(keys)
    return {k: v for k, v in d.items() if k not in keys_set}


def invert_dict(d: dict[K, Any]) -> dict[Any, K]:
    """Invert a dictionary (swap keys and values)."""
    return {v: k for k, v in d.items()}

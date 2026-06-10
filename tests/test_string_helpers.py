"""Tests for string_helpers module."""

from src.utils.string_helpers import camel_to_snake, slugify, truncate


def test_slugify_basic():
    assert slugify("Hello World") == "hello-world"


def test_slugify_special_chars():
    assert slugify("Hello, World!") == "hello-world"


def test_truncate_no_truncation():
    assert truncate("short", 10) == "short"


def test_truncate_with_truncation():
    assert truncate("a long string here", 10) == "a long ..."


def test_camel_to_snake():
    assert camel_to_snake("camelCase") == "camel_case"
    assert camel_to_snake("PascalCase") == "pascal_case"

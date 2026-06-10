"""Comprehensive tests for data_processing module."""

import pytest

from src.utils.data_processing import (
    chunk,
    deep_merge,
    flatten,
    group_by,
    invert_dict,
    omit_keys,
    pick_keys,
    unique,
)


class TestFlatten:
    def test_flat_list_unchanged(self):
        assert flatten([1, 2, 3]) == [1, 2, 3]

    def test_nested_one_level(self):
        assert flatten([[1, 2], [3, 4]]) == [1, 2, 3, 4]

    def test_deeply_nested(self):
        assert flatten([1, [2, [3, [4]]]]) == [1, 2, 3, 4]

    def test_empty_list(self):
        assert flatten([]) == []

    def test_mixed_types(self):
        assert flatten([1, [2, "three"], (4, 5)]) == [1, 2, "three", 4, 5]

    def test_tuples_flattened(self):
        assert flatten([(1, 2), (3, 4)]) == [1, 2, 3, 4]


class TestChunk:
    def test_even_split(self):
        assert chunk([1, 2, 3, 4], 2) == [[1, 2], [3, 4]]

    def test_uneven_split(self):
        assert chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]

    def test_size_larger_than_list(self):
        assert chunk([1, 2], 5) == [[1, 2]]

    def test_size_one(self):
        assert chunk([1, 2, 3], 1) == [[1], [2], [3]]

    def test_empty_list(self):
        assert chunk([], 3) == []

    def test_invalid_size_raises(self):
        with pytest.raises(ValueError, match="chunk size must be positive"):
            chunk([1, 2], 0)

    def test_negative_size_raises(self):
        with pytest.raises(ValueError):
            chunk([1, 2], -1)


class TestUnique:
    def test_no_duplicates(self):
        assert unique([1, 2, 3]) == [1, 2, 3]

    def test_with_duplicates(self):
        assert unique([1, 2, 2, 3, 1]) == [1, 2, 3]

    def test_preserves_order(self):
        assert unique([3, 1, 2, 1, 3]) == [3, 1, 2]

    def test_empty_list(self):
        assert unique([]) == []

    def test_all_same(self):
        assert unique([5, 5, 5]) == [5]

    def test_strings(self):
        assert unique(["a", "b", "a", "c"]) == ["a", "b", "c"]


class TestGroupBy:
    def test_group_by_length(self):
        result = group_by(["hi", "hey", "hello", "yo"], len)
        assert result == {2: ["hi", "yo"], 3: ["hey"], 5: ["hello"]}

    def test_group_by_first_char(self):
        result = group_by(["apple", "avocado", "banana"], lambda x: x[0])
        assert result == {"a": ["apple", "avocado"], "b": ["banana"]}

    def test_empty_iterable(self):
        assert group_by([], len) == {}

    def test_single_group(self):
        result = group_by([1, 2, 3], lambda x: "all")
        assert result == {"all": [1, 2, 3]}


class TestDeepMerge:
    def test_flat_merge(self):
        assert deep_merge({"a": 1}, {"b": 2}) == {"a": 1, "b": 2}

    def test_override_value(self):
        assert deep_merge({"a": 1}, {"a": 2}) == {"a": 2}

    def test_nested_merge(self):
        base = {"a": {"x": 1, "y": 2}}
        override = {"a": {"y": 3, "z": 4}}
        assert deep_merge(base, override) == {"a": {"x": 1, "y": 3, "z": 4}}

    def test_override_dict_with_non_dict(self):
        assert deep_merge({"a": {"x": 1}}, {"a": 5}) == {"a": 5}

    def test_empty_base(self):
        assert deep_merge({}, {"a": 1}) == {"a": 1}

    def test_empty_override(self):
        assert deep_merge({"a": 1}, {}) == {"a": 1}


class TestPickKeys:
    def test_pick_existing_keys(self):
        assert pick_keys({"a": 1, "b": 2, "c": 3}, ["a", "c"]) == {"a": 1, "c": 3}

    def test_pick_missing_keys_ignored(self):
        assert pick_keys({"a": 1}, ["a", "z"]) == {"a": 1}

    def test_pick_empty_keys(self):
        assert pick_keys({"a": 1}, []) == {}

    def test_pick_from_empty_dict(self):
        assert pick_keys({}, ["a"]) == {}


class TestOmitKeys:
    def test_omit_existing_keys(self):
        assert omit_keys({"a": 1, "b": 2, "c": 3}, ["b"]) == {"a": 1, "c": 3}

    def test_omit_missing_keys_ignored(self):
        assert omit_keys({"a": 1, "b": 2}, ["z"]) == {"a": 1, "b": 2}

    def test_omit_all_keys(self):
        assert omit_keys({"a": 1}, ["a"]) == {}

    def test_omit_empty_keys(self):
        assert omit_keys({"a": 1}, []) == {"a": 1}


class TestInvertDict:
    def test_simple_invert(self):
        assert invert_dict({"a": 1, "b": 2}) == {1: "a", 2: "b"}

    def test_empty_dict(self):
        assert invert_dict({}) == {}

    def test_string_values(self):
        assert invert_dict({1: "x", 2: "y"}) == {"x": 1, "y": 2}

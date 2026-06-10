"""Comprehensive tests for file_helpers module."""

import json

import pytest

from src.utils.file_helpers import (
    ensure_dir,
    file_extension,
    find_files,
    human_readable_size,
    read_json,
    safe_read_text,
    write_json,
)


class TestReadJson:
    def test_read_valid_json(self, tmp_path):
        f = tmp_path / "data.json"
        f.write_text('{"key": "value"}')
        assert read_json(f) == {"key": "value"}

    def test_read_json_list(self, tmp_path):
        f = tmp_path / "list.json"
        f.write_text("[1, 2, 3]")
        assert read_json(f) == [1, 2, 3]

    def test_read_nonexistent_raises(self, tmp_path):
        with pytest.raises(FileNotFoundError):
            read_json(tmp_path / "nope.json")


class TestWriteJson:
    def test_write_and_read_back(self, tmp_path):
        f = tmp_path / "out.json"
        data = {"name": "test", "values": [1, 2, 3]}
        write_json(f, data)
        assert json.loads(f.read_text()) == data

    def test_write_with_indent(self, tmp_path):
        f = tmp_path / "out.json"
        write_json(f, {"a": 1}, indent=4)
        content = f.read_text()
        assert "    " in content

    def test_write_unicode(self, tmp_path):
        f = tmp_path / "unicode.json"
        write_json(f, {"emoji": "🎉"})
        assert "🎉" in f.read_text()


class TestEnsureDir:
    def test_creates_directory(self, tmp_path):
        new_dir = tmp_path / "a" / "b" / "c"
        result = ensure_dir(new_dir)
        assert result.exists()
        assert result.is_dir()

    def test_existing_directory(self, tmp_path):
        result = ensure_dir(tmp_path)
        assert result == tmp_path


class TestFileExtension:
    def test_simple_extension(self):
        assert file_extension("file.txt") == "txt"

    def test_no_extension(self):
        assert file_extension("README") == ""

    def test_multiple_dots(self):
        assert file_extension("archive.tar.gz") == "gz"

    def test_hidden_file(self):
        # os.path.splitext treats .gitignore as stem with no extension
        assert file_extension(".gitignore") == ""

    def test_empty_string(self):
        assert file_extension("") == ""


class TestHumanReadableSize:
    def test_zero_bytes(self):
        assert human_readable_size(0) == "0 B"

    def test_bytes(self):
        assert human_readable_size(500) == "500 B"

    def test_kilobytes(self):
        assert human_readable_size(1024) == "1 KB"

    def test_megabytes(self):
        assert human_readable_size(1048576) == "1 MB"

    def test_gigabytes(self):
        assert human_readable_size(1073741824) == "1 GB"

    def test_fractional(self):
        assert human_readable_size(1500) == "1.5 KB"

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="size cannot be negative"):
            human_readable_size(-1)

    def test_terabytes(self):
        assert human_readable_size(1099511627776) == "1 TB"


class TestFindFiles:
    def test_find_all_files(self, tmp_path):
        (tmp_path / "a.txt").write_text("a")
        (tmp_path / "b.txt").write_text("b")
        sub = tmp_path / "sub"
        sub.mkdir()
        (sub / "c.txt").write_text("c")
        result = find_files(tmp_path, "*.txt")
        assert len(result) == 3

    def test_find_specific_pattern(self, tmp_path):
        (tmp_path / "data.json").write_text("{}")
        (tmp_path / "data.txt").write_text("")
        result = find_files(tmp_path, "*.json")
        assert len(result) == 1
        assert result[0].name == "data.json"

    def test_find_empty_dir(self, tmp_path):
        result = find_files(tmp_path, "*.py")
        assert result == []


class TestSafeReadText:
    def test_reads_existing_file(self, tmp_path):
        f = tmp_path / "hello.txt"
        f.write_text("hello world")
        assert safe_read_text(f) == "hello world"

    def test_returns_default_for_missing(self, tmp_path):
        assert safe_read_text(tmp_path / "nope.txt") == ""

    def test_custom_default(self, tmp_path):
        assert safe_read_text(tmp_path / "nope.txt", "fallback") == "fallback"

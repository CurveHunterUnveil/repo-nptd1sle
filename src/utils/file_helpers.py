"""File system utility functions."""

__all__ = [
    "read_json",
    "write_json",
    "ensure_dir",
    "file_extension",
    "human_readable_size",
    "find_files",
    "safe_read_text",
]

import json
import os
from pathlib import Path
from typing import Any


def read_json(path: str | Path) -> Any:
    """Read and parse a JSON file."""
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def write_json(path: str | Path, data: Any, indent: int = 2) -> None:
    """Write data to a JSON file."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=indent, ensure_ascii=False)
        f.write("\n")


def ensure_dir(path: str | Path) -> Path:
    """Create directory if it doesn't exist, return Path object."""
    p = Path(path)
    p.mkdir(parents=True, exist_ok=True)
    return p


def file_extension(filename: str) -> str:
    """Get the file extension (without dot), or empty string if none."""
    _, ext = os.path.splitext(filename)
    return ext.lstrip(".")


def human_readable_size(size_bytes: int) -> str:
    """Convert bytes to human-readable format."""
    if size_bytes < 0:
        raise ValueError("size cannot be negative")
    if size_bytes == 0:
        return "0 B"
    units = ["B", "KB", "MB", "GB", "TB"]
    i = 0
    size = float(size_bytes)
    while size >= 1024 and i < len(units) - 1:
        size /= 1024
        i += 1
    if size == int(size):
        return f"{int(size)} {units[i]}"
    return f"{size:.1f} {units[i]}"


def find_files(directory: str | Path, pattern: str = "*") -> list[Path]:
    """Find files matching a glob pattern in a directory (recursive)."""
    return sorted(Path(directory).rglob(pattern))


def safe_read_text(path: str | Path, default: str = "") -> str:
    """Read text from a file, returning default if file doesn't exist."""
    try:
        return Path(path).read_text(encoding="utf-8")
    except (FileNotFoundError, PermissionError):
        return default

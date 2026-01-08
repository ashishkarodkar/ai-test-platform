"""
json_utils.py
Brief: Reusable JSON utilities for reading, writing, and pretty-printing JSON files.
"""

import json
from pathlib import Path


def read_json(file_path: str):
    """Read JSON file and return Python object. Raises FileNotFoundError if missing."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"JSON file not found: {file_path}")
    with open(path, "r") as f:
        return json.load(f)


def write_json(file_path: str, data):
    """Write Python object to JSON file with indentation."""
    path = Path(file_path)
    with open(path, "w") as f:
        json.dump(data, f, indent=4)


def pretty_print_json(data):
    """Print Python object as readable JSON."""
    print(json.dumps(data, indent=4))

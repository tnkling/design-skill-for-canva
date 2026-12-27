"""Shared helpers for private, staged Canva production jobs."""

import csv
import json
import os
import shutil
import tempfile
import unicodedata
from contextlib import contextmanager
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def require(ok, message):
    if not ok:
        raise ValueError(message)


@contextmanager
def stage(target):
    target = Path(target).expanduser().absolute()
    require(
        not target.resolve().is_relative_to(ROOT),
        "Choose an output outside the installed skill",
    )
    require(
        not target.exists() and not target.is_symlink(), "Choose a new output directory"
    )
    target.parent.mkdir(parents=True, exist_ok=True)
    folder = Path(tempfile.mkdtemp(dir=target.parent))
    try:
        yield folder
        require(not target.exists(), "Output already exists")
        os.rename(folder, target)
    finally:
        if folder.is_dir():
            shutil.rmtree(folder)


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))


def write_json(path, data):
    path.write_text(
        json.dumps(data, indent=2, ensure_ascii=False, allow_nan=False) + "\n",
        encoding="utf8",
    )


def rows(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        table = csv.reader(f, strict=True)
        headers = [field.strip() for field in next(table, [])]
        require(
            headers and len(set(headers)) == len(headers) and all(headers),
            "Use unique, nonempty CSV headers",
        )
        data = []
        for i, record in enumerate(table, 1):
            require(any(value.strip() for value in record), f"Blank CSV record {i}")
            require(len(record) == len(headers), f"Row {i} column count mismatch")
            data.append(
                {
                    key: unicodedata.normalize("NFC", value.strip())
                    for key, value in zip(headers, record)
                }
            )
    require(data, "No CSV records")
    return data


def run(parser, func):
    try:
        result = func(parser.parse_args())
    except ImportError as exc:
        parser.error(f"Missing optional dependency {exc.name}. See requirements.txt")
    except (ValueError, OSError, TypeError, KeyError, IndexError, csv.Error) as exc:
        parser.error(
            str(exc)
            if type(exc) is ValueError
            else f"Invalid data or inaccessible file ({type(exc).__name__})"
        )
    print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
    return int(bool(result.get("review")))

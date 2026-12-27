"""Opt-in private component references. No account lookup or cross-workspace fallback."""

import argparse
import re
from pathlib import Path

from project import persist
from studio import ROOT, read_json, require, run


def execute(a):
    path = a.catalog.expanduser()
    require(
        not path.is_symlink() and not path.resolve().is_relative_to(ROOT),
        "Keep a private catalog outside the skill",
    )
    require(
        re.fullmatch("[A-Za-z0-9_-]+", a.workspace), "Provide a stable workspace alias"
    )
    if a.command == "init":
        require(not path.exists(), "Catalog already exists")
        path.parent.mkdir(parents=True, exist_ok=True)
        persist(path, dict(schema=1, workspace=a.workspace, entries={}))
        return {"entries": 0}
    doc = read_json(path)
    require(
        doc["schema"] == 1 and doc["workspace"] == a.workspace, "Verify catalog scope"
    )
    entries = doc["entries"]
    if a.command == "find":
        matches = {
            key: val
            for key, val in entries.items()
            if a.query.casefold()
            in " ".join([key, val["kind"], *val["tags"]]).casefold()
        }
        return {"matches": matches if a.details else list(matches)}
    require(re.fullmatch("[A-Za-z0-9_-]+", a.key), "Choose a simple versioned key")
    if a.command == "save":
        require(a.key not in entries, "Use a new key for a new version")
        require(
            all(re.fullmatch(r"[\w -]{1,120}", s) for s in [a.ref, *a.tags]),
            "Store a plain asset ID or local alias and simple tags",
        )
        entries[a.key] = dict(ref=a.ref, kind=a.kind, tags=a.tags, rights=a.rights)
    else:
        require(a.key in entries, "Missing catalog entry")
        del entries[a.key]
    persist(path, doc)
    return {"entries": len(entries), "action": a.command}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("catalog", type=Path)
    p.add_argument("--workspace", required=True)
    cmds = p.add_subparsers(dest="command", required=True)
    cmds.add_parser("init")
    save = cmds.add_parser("save")
    save.add_argument("key")
    save.add_argument("--ref", required=True)
    save.add_argument(
        "--kind",
        choices=[
            "alphabet",
            "graphic",
            "layout",
            "widget",
            "pattern",
            "font",
            "palette",
            "other",
        ],
        required=True,
    )
    save.add_argument(
        "--rights", choices=["unknown", "restricted", "confirmed"], default="unknown"
    )
    save.add_argument("--tags", nargs="*", default=[])
    find = cmds.add_parser("find")
    find.add_argument("query")
    find.add_argument("--details", action="store_true")
    cmds.add_parser("forget").add_argument("key")
    raise SystemExit(run(p, execute))

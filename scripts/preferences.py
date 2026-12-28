"""Maintain explicitly requested design preferences in one owner's private local file."""

import argparse
import re
import sys
from pathlib import Path

from project import persist
from studio import ROOT, read_json, require, run

SCHEMA = "canva-design-preferences-v1"


def alias(value):
    return isinstance(value, str) and re.fullmatch(r"[A-Za-z0-9_-]{1,64}", value)


def valid_note(text):
    return (
        isinstance(text, str)
        and 0 < len(text) <= 400
        and text == text.strip()
        and text.isprintable()
        and not re.search(r"(?:[a-z]+://|www\.|@)", text, re.I)
    )


def check(doc, workspace):
    require(
        isinstance(doc, dict)
        and set(doc) == {"schema", "workspace", "scopes"}
        and doc["schema"] == SCHEMA
        and doc["workspace"] == workspace
        and isinstance(doc["scopes"], dict),
        "Check the preference file and workspace",
    )
    for scope, entries in doc["scopes"].items():
        require(alias(scope) and isinstance(entries, dict), "Invalid scope")
        for key, entry in entries.items():
            require(
                alias(key)
                and isinstance(entry, dict)
                and set(entry) == {"choice", "note"}
                and entry["choice"] in ("prefer", "avoid")
                and valid_note(entry["note"]),
                "Invalid preference entry",
            )


def execute(a):
    f = a.file.expanduser()
    require(
        not f.is_symlink()
        and not f.resolve().is_relative_to(ROOT)
        and f.name.endswith(".private.json"),
        "Use a private file ending in .private.json outside the skill",
    )
    require(
        all(alias(value) for value in (a.workspace, a.scope, getattr(a, "key", "ok"))),
        "Use short alphanumeric aliases with optional hyphens or underscores",
    )
    doc = {"schema": SCHEMA, "workspace": a.workspace, "scopes": {}}
    if f.exists():
        require(f.is_file(), "Choose a regular preference file")
        doc = read_json(f)
        check(doc, a.workspace)
    entries = doc["scopes"].get(a.scope, {})
    if a.action == "show":
        return {"preferences": entries}
    if a.action == "forget":
        require(a.key in entries, "No such preference in this scope")
        del entries[a.key]
    else:
        require(
            (a.key in entries) == (a.action == "revise"),
            "Remember requires a new key and revise requires an existing key",
        )
        note = sys.stdin.read(402).removesuffix("\n")
        require(
            valid_note(note),
            "Use one short design observation without links or contact data",
        )
        entries[a.key] = {"choice": a.choice, "note": note}
    if entries:
        doc["scopes"][a.scope] = entries
    else:
        doc["scopes"].pop(a.scope, None)
    check(doc, a.workspace)
    f.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    persist(f, doc)
    return {"action": a.action, "count": len(entries)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--workspace", required=True)
    parser.add_argument("--scope", required=True)
    actions = parser.add_subparsers(dest="action", required=True)
    actions.add_parser("show")
    actions.add_parser("forget").add_argument("key")
    for action in ("remember", "revise"):
        cmd = actions.add_parser(action, help="Read one preference from standard input")
        cmd.add_argument("key")
        cmd.add_argument("choice", choices=["prefer", "avoid"])
    raise SystemExit(run(parser, execute))

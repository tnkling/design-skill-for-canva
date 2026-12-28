"""Test consent boundaries and file isolation with fictional taste notes."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from test_tools import ROOT


class Preferences(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "owner.private.json"

    def invoke(self, *args, workspace="studio", scope="menus", note="", code=0):
        proc = subprocess.run(
            [
                sys.executable,
                str(ROOT / "scripts/preferences.py"),
                str(self.path),
                "--workspace",
                workspace,
                "--scope",
                scope,
                *args,
            ],
            input=note,
            text=True,
            capture_output=True,
        )
        self.assertEqual(proc.returncode, code, proc.stderr)
        if note:
            self.assertNotIn(note.strip(), proc.stdout + proc.stderr)
        return json.loads(proc.stdout) if proc.stdout else None

    def test_scope_and_correction(self):
        self.assertEqual(self.invoke("show")["preferences"], {})
        self.assertFalse(self.path.exists())
        self.invoke(
            "remember", "title", "prefer", note="A single stamp holds the corner.\n"
        )
        self.invoke("show", workspace="wrong", code=2)
        self.assertEqual(self.invoke("show", scope="cards")["preferences"], {})
        self.invoke(
            "remember", "title", "prefer", scope="cards", note="Ink in two colors"
        )
        self.invoke("remember", "title", "avoid", note="Accidental replacement", code=2)
        self.invoke("revise", "title", "avoid", note="Outline type loses counters")
        self.assertEqual(
            self.invoke("show")["preferences"]["title"],
            {"choice": "avoid", "note": "Outline type loses counters"},
        )
        self.invoke("forget", "title")
        self.assertEqual(self.invoke("show")["preferences"], {})
        self.assertEqual(
            self.invoke("show", scope="cards")["preferences"]["title"]["note"],
            "Ink in two colors",
        )
        self.assertNotIn("Outline type", self.path.read_text())

    def test_wrong_file(self):
        original = '{"schema":1,"workspace":"studio","entries":{}}'
        self.path.write_text(original)
        self.invoke("remember", "ink", "prefer", note="Deep violet", code=2)
        self.assertEqual(self.path.read_text(), original)
        target = self.path
        self.path = target.parent / "link.private.json"
        self.path.symlink_to(target)
        self.invoke("show", code=2)

    def test_rejected_writes(self):
        for note in ["https://example.org", "hello@example.org", "one\ntwo", "n" * 401]:
            self.invoke("remember", "type", "prefer", note=note, code=2)
        self.invoke("revise", "unknown", "prefer", note="A light heading", code=2)
        self.invoke("forget", "unknown", code=2)
        self.assertFalse(self.path.exists())

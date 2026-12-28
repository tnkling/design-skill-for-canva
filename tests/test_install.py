"""Run the installed release offline, including the failure cases new users encounter."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

from test_tools import ROOT


class Install(unittest.TestCase):
    def test_fresh_and_damaged(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "release"
            subprocess.run(
                [sys.executable, str(ROOT / "tools/package.py"), str(dest)],
                cwd=tmp,
                check=True,
            )
            folder = dest / "design-skill-for-canva"
            with ZipFile(folder.with_suffix(".zip")) as z:
                z.extractall(dest)
            self.assertFalse((folder / ".github").exists())
            self.assertEqual(
                (folder / "design-skill-for-canva.txt").read_bytes(),
                folder.with_suffix(".txt").read_bytes(),
            )
            cmd = [
                sys.executable,
                "-B",
                "-E",
                "-S",
                str(folder / "scripts/check-install.py"),
            ]
            check = subprocess.run(cmd + ["--media"], capture_output=True, cwd=tmp)
            self.assertEqual(check.returncode, 1)
            self.assertFalse(any(folder.rglob("__pycache__")))
            (folder / "references/visual-taste.md").unlink()
            fail = subprocess.run(cmd, capture_output=True, cwd=tmp)
            self.assertEqual(fail.returncode, 2)
            self.assertIn(b"visual-taste.md", fail.stderr)

    def test_template_notices(self):
        notice = (ROOT / "LICENSE-MIT").read_text(encoding="utf8").strip()
        for name in ["preview", "showcase"]:
            self.assertIn(
                notice, (ROOT / "assets" / (name + ".html")).read_text(encoding="utf8")
            )

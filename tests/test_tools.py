"""Exercise the public commands using synthetic jobs and disposable PDF proofs."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.utils import ImageReader
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]


def tool(name, *args, code=0):
    result = subprocess.run([sys.executable, str(ROOT / "scripts" / (name + ".py")),
                             *map(str, args)], text=True, capture_output=True)
    if result.returncode != code:
        raise AssertionError((result.returncode, result.stderr, result.stdout))
    return json.loads(result.stdout) if result.stdout else None


def size(w, h, unit, *args, code=0):
    return tool("check-resolution", "--size", w, h, "--unit", unit, *args, code=code)


class Checks(unittest.TestCase):
    def test_portable(self):
        tool("build-portable", "--check")

    def test_iso_bleed(self):
        self.assertEqual(size(210, 297, "mm", "--ppi", 300, "--bleed", 3)["frame_target_px"],
                         [2552, 3579])

    def test_flexible(self):
        self.assertEqual(size(18, 24, "in", "--ppi", 150)["frame_target_px"], [2700, 3600])
        self.assertEqual(size(8.5, 11, "in", "--ppi", 300)["frame_target_px"], [2550, 3300])
        self.assertEqual(size(10.16, 15.24, "cm", "--ppi", 300)["frame_target_px"], [1200, 1800])

    def test_crop(self):
        args = ("--ppi", 300, "--pixels", 3600, 5400, "--fit")
        crop = size(16, 20, "in", *args, "cover", code=1)
        self.assertEqual(crop["effective_ppi"], 225)
        self.assertEqual(crop["source_target_px"], [4800, 7200])
        self.assertEqual(size(16, 20, "in", *args, "contain", code=1)["effective_ppi"], 270)

    def test_screen(self):
        self.assertEqual(size(1080, 1920, "px")["target_px"], [1080, 1920])
        size(1080, 1920, "px", "--pixels", 1920, 1080, code=1)
        size(1080, 1920, "px", "--ppi", 300, code=2)

    def test_invalid(self):
        for x in [0, -1, "nan", "infinity"]:
            size(x, 7, "in", "--ppi", 300, code=2)
        size(4, 6, "in", "--ppi", 300, "--pixels", 400, 600, code=2)
        size(4, 6, "in", "--ppi", 300, "--bleed", -1, code=2)

    def test_pdf(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "proof.pdf"
            c = Canvas(str(path), pagesize=(288, 432))
            c.drawString(20, 140, "Synthetic proof")
            c.showPage()
            c.beginForm("art")
            c.drawImage(ImageReader(Image.new("RGB", (300, 150))), 0, 0, 72, 36)
            c.endForm()
            c.translate(144, 100)
            c.rotate(90)
            c.scale(2, 2)
            c.doForm("art")
            c.save()
            args = ("validate-pdf", path, "--size", 4, 6, "--unit", "in", "--pages")
            report = tool(*args, 2, "--ppi", 300, code=1)
            self.assertEqual(report["pages"][0]["images"], [])
            self.assertEqual(report["pages"][1]["images"][0]["ppi_xy"], [150, 150])
            self.assertEqual(len(report["review"]), 1)
            tool(*args, 2, "--ppi", 150)
            tool(*args, 1, "--ppi", 150, code=1)
            wrong = tool("validate-pdf", path, "--size", 6, 4, "--unit", "in",
                         "--pages", 2, "--ppi", 150, code=1)
            self.assertEqual(len(wrong["review"]), 2)
            path.write_bytes(b"broken")
            tool(*args, 2, "--ppi", 150, code=2)

"""Exercise v3 tools with synthetic sources. All outputs go to a temporary directory."""

import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET

import pypdfium2 as pdf
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw
from pypdf import PdfReader
from reportlab.pdfgen.canvas import Canvas
from test_tools import ROOT, tool


class Studio(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.job = Path(tmp.name)
        self.sheet = self.job / "tiles.png"
        self.csv = self.job / "list.csv"
        self.csv.write_text("name\nAA\nB\nAA\nABBA\n")
        self.parts = self.job / "parts"
        self.words = self.job / "words"
        self.base = self.job / "base.pdf"
        art = Image.new("RGBA", (240, 120))
        draw = ImageDraw.Draw(art)
        draw.rectangle((10, 10, 110, 110), fill="#c52021")
        draw.rectangle((40, 40, 80, 80), fill=(0, 0, 0, 0))
        draw.ellipse((135, 15, 225, 105), fill="#126050")
        art.save(self.sheet)
        c = Canvas(str(self.base), pagesize=(252, 144))
        c.drawString(8, 12, "Test")
        c.save()

    def split(self):
        tool(
            "components",
            "split",
            self.sheet,
            self.parts,
            "--alphabet",
            "AB",
            "--columns",
            2,
        )

    def compose(self):
        self.split()
        tool(
            "components",
            "compose",
            self.csv,
            self.parts,
            self.words,
            "--width",
            400,
            "--height",
            72,
        )

    def test_csv(self):
        result = tool("components", "inventory", ROOT / "examples/names.csv", "--upper")
        self.assertEqual(result["rows"], 30)
        self.assertEqual(result["unique_values"], 29)
        self.assertEqual(result["characters"], "ABCDEFGHIJKLMNOPQRSTUVWXYZ")
        self.csv.write_text("name\nA\u0301\nÁ\n")
        self.assertEqual(tool("components", "inventory", self.csv)["characters"], "Á")

    def test_blank_record(self):
        for record in ["", "  ", '""']:
            self.csv.write_text(f"name\nA\n{record}\nB\n")
            tool("components", "inventory", self.csv, code=2)
        self.csv.write_text('name,note\nA,"two\nlines"\nB,\n')
        self.assertEqual(tool("components", "inventory", self.csv)["rows"], 2)

    def test_shifted_master(self):
        from pypdf import PdfWriter, Transformation

        self.compose()
        writer = PdfWriter(clone_from=self.base)
        page = writer.pages[0]
        page.add_transformation(Transformation().translate(-12, 8))
        page.mediabox.lower_left = (-12, 8)
        page.mediabox.upper_right = (240, 152)
        shifted = self.job / "offset.pdf"
        writer.write(shifted)
        rendered = []
        for i, file in enumerate([self.base, shifted]):
            out = self.job / str(i)
            tool(
                "paper",
                "personalize",
                file,
                out,
                "--words",
                self.words,
                "--box",
                20,
                30,
                200,
                60,
            )
            with pdf.PdfDocument(out / "personalized.pdf") as doc:
                rendered.append(doc[0].render(scale=2).to_pil().tobytes())
        self.assertTrue(rendered[0] == rendered[1])

    def test_rejects_false_sheet(self):
        tool(
            "components",
            "split",
            self.sheet,
            self.parts,
            "--alphabet",
            "ABC",
            "--columns",
            3,
            code=2,
        )
        self.assertFalse(self.parts.exists())
        self.split()
        self.csv.write_text("name\nC\n")
        tool(
            "components",
            "compose",
            self.csv,
            self.parts,
            self.words,
            "--width",
            100,
            "--height",
            40,
            code=2,
        )
        self.assertFalse(self.words.exists())

    def test_grid_and_graphics(self):
        labels = self.job / "labels.json"
        labels.write_text('["square","circle"]')
        args = (
            "components",
            "split",
            self.sheet,
            self.parts,
            "--grid",
            "--labels",
            labels,
            "--columns",
            2,
        )
        tool(*args)
        self.assertEqual(
            json.loads((self.parts / "parts.json").read_text())["square"],
            "part-001.png",
        )
        tool(*args, code=2)

    def test_words_and_print(self):
        self.compose()
        items = json.loads((self.words / "placements.private.json").read_text())
        self.assertEqual([len(r["letters"]) for r in items], [2, 1, 2, 4])
        self.assertEqual(
            (self.words / items[0]["file"]).read_bytes(),
            (self.words / items[2]["file"]).read_bytes(),
        )
        tags = self.job / "tags"
        tool(
            "paper",
            "personalize",
            self.base,
            tags,
            "--words",
            self.words,
            "--box",
            20,
            30,
            200,
            60,
        )
        proof = tags / "personalized.pdf"
        with pdf.PdfDocument(proof) as doc:
            self.assertEqual(len(doc), 4)
            counts = []
            for pg in doc:
                counts.append(
                    len(list(pg.get_objects(filter=[pdf.raw.FPDF_PAGEOBJ_IMAGE])))
                )
                pg.close()
            self.assertEqual(counts, [1, 1, 1, 1])
        reports = tool("paper", "impose", proof, self.job / "out", "--sheet", 8.5, 11)
        self.assertEqual(
            (reports["columns"], reports["rows"], reports["items"]), (2, 5, 4)
        )
        x = tool(
            "validate-pdf",
            self.job / "out/sheets.pdf",
            "--size",
            8.5,
            11,
            "--pages",
            1,
            "--unit",
            "in",
            "--ppi",
            300,
        )
        self.assertEqual(len(x["pages"][0]["images"]), 4)
        tool("paper", "impose", proof, self.job / "small", "--sheet", 1, 1, code=2)

    def test_font(self):
        self.split()
        args = (
            "components",
            "font",
            self.parts,
            self.job / "font",
            "--family",
            "Synthetic Test",
            "--smallcaps",
        )
        tool(*args, code=2)
        tool(*args, "--original")
        font = self.job / "font/Display.ttf"
        with TTFont(font) as f:
            cmap = f.getBestCmap()
            self.assertEqual(cmap[65], cmap[97])
            self.assertEqual(f["glyf"][cmap[65]].numberOfContours, 2)
        printargs = (
            "paper",
            "personalize",
            self.base,
            self.job / "type",
            "--csv",
            self.csv,
            "--font",
            font,
            "--box",
            10,
            20,
            210,
            60,
        )
        tool(*printargs, code=2)
        tool(*printargs, "--embed")
        doc = PdfReader(self.job / "type/personalized.pdf")
        self.assertEqual(
            [p.extract_text().splitlines()[-1] for p in doc.pages],
            ["AA", "B", "AA", "ABBA"],
        )

    def test_navigation(self):
        p = self.job / "planner.pdf"
        c = Canvas(str(p), pagesize=(300, 400))
        for n in range(3):
            c.drawString(40, 350, str(n))
            c.showPage()
        c.save()
        result = tool(
            "paper",
            "navigate",
            p,
            self.job / "linked",
            "--map",
            ROOT / "examples/links.json",
        )
        self.assertEqual(result["links"], 4)
        error = self.job / "bad.json"
        error.write_text('{"links":[{"from":1,"to":2,"rect":[250,70,200,20]}]}')
        tool("paper", "navigate", p, self.job / "invalid", "--map", error, code=2)

    def test_library(self):
        path = self.job / "mine.json"
        lib = ("library", path, "--workspace", "scope")
        tool(*lib, "init")
        tool(
            *lib,
            "save",
            "set1",
            "--kind",
            "alphabet",
            "--ref",
            "asset-id",
            "--tags",
            "rose",
        )
        tool("library", path, "--workspace", "other", "find", "rose", code=2)
        tool(
            *lib,
            "save",
            "set2",
            "--kind",
            "graphic",
            "--ref",
            "https://example.org",
            code=2,
        )
        self.assertEqual(tool(*lib, "find", "rose")["matches"], ["set1"])
        tool(*lib, "forget", "set1")
        self.assertEqual(tool(*lib, "find", "rose")["matches"], [])

    def test_pattern(self):
        for mode in ["gingham", "dots", "daisy", "frame"]:
            dest = self.job / mode
            tool("decor", mode, dest, "--n", 3)
            for f in dest.glob("*.svg"):
                ET.parse(f)
            if mode != "frame":
                self.assertEqual((dest / "repeat.svg").read_text().count("<g "), 9)

    def test_widget(self):
        spec = json.loads((ROOT / "examples/party.json").read_text())
        spec["title"] = "</script><script>bad()</script>"
        src = self.job / "widget.json"
        src.write_text(json.dumps(spec))
        dest = self.job / "proof"
        x = tool("experience", src, dest)
        self.assertEqual(x["activities"], 10)
        self.assertNotIn("><script>bad()", (dest / "preview.html").read_text())
        spec["cards"][1]["questions"][0]["answer"] = 99
        src.write_text(json.dumps(spec))
        tool("experience", src, self.job / "bad", code=2)

    def test_showcase(self):
        for mode in ["print", "phone", "motion", "site"]:
            dest = self.job / mode
            x = tool(
                "showcase",
                mode,
                dest,
                self.sheet,
                self.sheet,
                "--title",
                "<test>",
                "--event",
                ROOT / "examples/event.json",
            )
            self.assertEqual(x["pages"], 2)
            proof = (dest / "proof.html").read_text()
            self.assertNotIn("<test>", proof)
            self.assertEqual(proof.count("data:image/png;base64,"), 2)

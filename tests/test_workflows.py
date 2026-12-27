"""Use temporary synthetic records, links and files. No account or network access."""
import json
import tempfile
import unittest
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from PIL import Image
from test_tools import ROOT, tool


class Workflows(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.doc = self.folder / "record.json"
        self.doc.write_bytes((ROOT / "examples/collection.json").read_bytes())

    def write(self, data):
        self.doc.write_text(json.dumps(data))

    def test_preflight(self):
        x = tool("project", self.doc, "plan", code=1)
        self.assertEqual(x["items"]["ticket"]["frame_target_px"], [1050,600])
        self.assertEqual(x["items"]["sign"]["art"]["sprig-1"]["effective_ppi"], 200)
        self.assertEqual(x["items"]["story"]["target_px"], [1080,1920])
        self.assertEqual(len(x["review"]), 2)

    def test_low_resolution(self):
        data = json.loads(self.doc.read_text())
        data["design"]["assets"]["sprig"].update(pixels=[1060,1484],rights="confirmed")
        data["items"][0]["placements"][0]["frame"] = [5,7]
        self.write(data)
        x = tool("project",self.doc,"plan",code=1)
        self.assertEqual(x["items"]["ticket"]["art"]["sprig-1"]["effective_ppi"],212)

    def test_interrupt_and_resume(self):
        args = ("project", self.doc)
        mark = (*args, "mark","ticket")
        tool(*mark,"started","--note","Attempting create")
        saved = self.doc.read_bytes()
        self.assertEqual(tool(*args,"resume",code=1)["items"]["ticket"],"reconcile")
        tool(*mark,"started","--note","Duplicate",code=2)
        tool(*mark,"checked","--note","Missing ID",code=2)
        tool(*mark,"created","--note","https://example.org/private","--design-id","abc",code=2)
        self.assertEqual(saved,self.doc.read_bytes())
        tool(*mark,"created","--design-id","abc","--note","Located existing design")
        tool(*mark,"checked","--note","Test proof reviewed")
        self.assertEqual(tool(*args,"resume")["items"]["ticket"],"checked")
        private = tool(*args,"resume","--private-details")
        self.assertEqual(private["private"]["ticket"]["design_id"],"abc")
        self.assertNotIn("private",tool(*args,"resume"))
        data = json.loads(self.doc.read_text())
        self.assertEqual(len(data["progress"]["ticket"]["history"]),3)
        data["design"]["palette"]["ink"] = "#000000"
        self.write(data)
        self.assertEqual(tool(*args,"resume",code=1)["items"]["ticket"],"reconcile")

    def test_blocked(self):
        args = ("project", self.doc,"mark","story")
        for state in ("started","blocked","pending"):
            tool(*args,state,"--note","Synthetic evidence")
        self.assertEqual(tool("project",self.doc,"resume")["items"]["story"],"pending")

    def test_invalid_project(self):
        d = json.loads(self.doc.read_text())
        d["items"].append(d["items"][0])
        self.write(d)
        tool("project",self.doc,"plan",code=2)

    def test_color(self):
        self.assertEqual(tool("qa","contrast","#FFFFFF","#000000")["contrast"],21)
        tool("qa","contrast","#aaaaaa","#ffffff",code=1)
        tool("qa","contrast","red","blue",code=2)

    def test_layout(self):
        tool("qa","layout",ROOT/"examples/boxes.json")
        self.write({"size":[100,100],"margin":5,"boxes":[
            {"id":"a","rect":[1,5,30,10]}, {"id":"b","rect":[10,5,20,10]}]})
        self.assertEqual(len(tool("qa","layout",self.doc,code=1)["review"]),2)

    def test_compare_and_alpha(self):
        first, last = self.folder/"a.png", self.folder/"b.png"
        im = Image.new("RGBA",(100,100))
        im.save(first)
        tool("qa","transparency",first,code=1)
        im.paste((0,0,0,255),(10,10,30,30))
        im.save(last)
        tool("qa","transparency",last)
        tool("qa","compare",last,last)
        diff = tool("qa","compare",first,last,code=1)
        self.assertEqual(diff["changed_bounds"],[10,10,30,30])
        self.assertEqual(diff["changed_percent"],4)
        im.resize((100,200)).save(first)
        tool("qa","compare",first,last,"--align",code=1)
        Image.new("RGB",(50,50),"white").save(last)
        tool("qa","transparency",last,code=1)

    def test_package(self):
        buyer = self.folder/"buyer"
        buyer.mkdir()
        self.write({"files":["card.txt"],"max_bytes_each":10})
        args = ("qa","package",buyer,self.doc)
        tool(*args,code=1)
        (buyer/"card.txt").write_text("abc")
        tool(*args)
        (buyer/"card.txt").write_text("too many characters")
        (buyer/"owner.json").write_text("{}")
        self.assertEqual(len(tool(*args,code=1)["review"]),2)
        self.write({"files":["card.txt"],"max_files":1})
        self.assertIn("Too many files",tool(*args,code=1)["review"])
        self.write({"files":["../other"]})
        tool(*args,code=2)

    def test_pdf_links(self):
        file = self.folder / "test.pdf"
        def create(url):
            c = Canvas(str(file))
            c.drawString(20,100,"Open")
            if url:
                c.linkURL(url,(20,100,60,120))
            c.save()
        create(None)
        tool("qa","links",file,code=1)
        url = "https://example.org/approved"
        create(url)
        self.doc.write_text(url)
        tool("qa","links",file,"--expected",self.doc)
        create("https://www.canva.com/design/test/edit?private=123")
        x = tool("qa","links",file,"--expected",self.doc,code=1)
        self.assertNotIn("private",str(x))
        self.assertEqual(len(x["review"]),2)

"""Make a fixed personalization proof, impose Canva exports, or add planner navigation."""

import argparse
import math
from io import BytesIO
from pathlib import Path

from measure import nonnegative, positive
from studio import read_json, require, rows, run, stage, write_json


def open_pdf(path):
    from pypdf import PdfReader

    doc = PdfReader(path)
    require(not doc.is_encrypted and len(doc.pages), "Use an unlocked PDF")
    return doc


def page_size(page):
    require(
        page.user_unit == 1 and page.rotation == 0,
        "Use unrotated pages in standard PDF points",
    )
    require(
        all(abs(i - j) < 0.01 for i, j in zip(page.cropbox, page.mediabox)),
        "Export without crop marks or differing crop boxes",
    )
    return float(page.mediabox.width), float(page.mediabox.height)


def save(writer, out, name):
    file = out / name
    writer.write(file)
    require(len(open_pdf(file).pages) == len(writer.pages), "Page count changed")
    return file


def impose(a):
    from pypdf import PdfWriter, Transformation

    doc = open_pdf(a.pdf)
    output = PdfWriter()
    w, h = page_size(doc.pages[0])
    sw, sh = [float(n) * 72 for n in a.sheet]
    margin, gap = float(a.margin) * 72, float(a.gap) * 72
    cols = math.floor((sw - 2 * margin + gap + 1e-6) / (w + gap))
    nr = math.floor((sh - 2 * margin + gap + 1e-6) / (h + gap))
    require(min(nr, cols) > 0, "No item fits without scaling")
    cap = cols * nr
    x0 = (sw - cols * w - (cols - 1) * gap) / 2
    y0 = (sh - nr * h - (nr - 1) * gap) / 2
    for index, page in enumerate(doc.pages):
        iw, ih = page_size(page)
        require(abs(iw - w) < 0.01 and abs(ih - h) < 0.01, "Mixed page sizes")
        require(
            not page.get("/Annots"),
            "Impose flat printable pages without links or forms",
        )
        if index % cap == 0:
            sheet = output.add_blank_page(sw, sh)
        row, col = divmod(index % cap, cols)
        x = x0 + col * (w + gap)
        y = sh - y0 - h - row * (h + gap)
        sheet.merge_transformed_page(
            page,
            Transformation().translate(
                x - float(page.mediabox.left), y - float(page.mediabox.bottom)
            ),
        )
    with stage(a.out) as out:
        save(output, out, "sheets.pdf")
    return dict(
        items=len(doc.pages), columns=cols, rows=nr, sheets=len(output.pages), scale=1
    )


def personalize(a):
    import re

    from fontTools.ttLib import TTFont as Font
    from PIL import Image
    from pypdf import PdfReader, PdfWriter, Transformation
    from reportlab.lib.colors import HexColor
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.pdfgen.canvas import Canvas

    src = open_pdf(a.pdf)
    require(
        len(src.pages) == 1 and not src.pages[0].get("/Annots"),
        "Use a single flat template page",
    )
    base = src.pages[0]
    w, h = page_size(base)
    origin = Transformation().translate(
        -float(base.mediabox.left), -float(base.mediabox.bottom)
    )
    x, top, width, height = [float(v) for v in a.box]
    require(
        min(x, top) >= 0
        and min(width, height) > 0
        and x + width <= w + 0.01
        and top + height <= h + 0.01,
        "Check box bounds in PDF points from top left",
    )
    output = PdfWriter()
    fit = []
    review = []
    if a.words:
        records = read_json(a.words / "placements.private.json")
        require(records, "Empty batch")
    else:
        require(
            a.font and a.embed,
            "Use an authorized TTF and confirm embedding rights with --embed",
        )
        require(re.fullmatch("#[0-9a-fA-F]{6}", a.ink), "Supply #RRGGBB")
        pdfmetrics.registerFont(TTFont("custom", str(a.font)))
        with Font(a.font) as font:
            cmap = set(font.getBestCmap())
        records = rows(a.csv)
    for idx, item in enumerate(records, 1):
        stream = BytesIO()
        c = Canvas(stream, pagesize=(w, h))
        if a.words:
            image = (a.words / item["file"]).resolve()
            require(
                image.is_relative_to(a.words.resolve())
                and image.suffix.lower() == ".png"
                and item["row"] == idx,
                "Invalid graphic manifest",
            )
            with Image.open(image) as im:
                iw, ih = im.size
            require([iw, ih] == item["size"], "Changed image, recheck placement")
            scale = min(width / iw, height / ih, 72 / float(a.ppi))
            pw, ph = iw * scale, ih * scale
            c.drawImage(
                str(image),
                x + (width - pw) / 2,
                h - top - (height + ph) / 2,
                pw,
                ph,
                mask="auto",
            )
            fit.append(
                dict(row=idx, placed_height_pt=round(ph, 2), ppi=round(72 / scale, 2))
            )
            if ph < float(a.minimum):
                review.append(f"Row {idx} below minimum artwork height")
        else:
            value = item[a.field]
            require(
                value and all(ord(ch) in cmap and ch.isprintable() for ch in value),
                f"Row {idx} missing or unsupported text",
            )
            up, down = pdfmetrics.getAscentDescent("custom", 1)
            size = min(
                float(a.max_size),
                width / pdfmetrics.stringWidth(value, "custom", 1),
                height / (up - down),
            )
            c.setFont("custom", size)
            c.setFillColor(HexColor(a.ink))
            c.drawCentredString(
                x + width / 2, h - top - height / 2 - size * (up + down) / 2, value
            )
            fit.append(dict(row=idx, font_pt=round(size, 2)))
            if size < float(a.minimum):
                review.append(f"Row {idx} below minimum type size")
        c.showPage()
        c.save()
        stream.seek(0)
        page = output.add_blank_page(w, h)
        page.merge_transformed_page(base, origin)
        page.merge_page(PdfReader(stream).pages[0])
    with stage(a.out) as out:
        save(output, out, "personalized.pdf")
        write_json(out / "fit.private.json", fit)
    return dict(count=len(fit), review=review)


def navigate(a):
    from pypdf import PdfWriter
    from pypdf.annotations import Link

    original = open_pdf(a.pdf)
    writer = PdfWriter(clone_from=original)
    spec = read_json(a.map)
    total = len(writer.pages)
    seen = set()
    locations = []
    for rule in spec["links"]:
        source = rule["from"]
        dest = rule["to"]
        require(isinstance(dest, int) and 1 <= dest <= total, "Invalid target")
        sources = range(1, total + 1) if source == "all" else [source]
        for num in sources:
            require(isinstance(num, int) and 1 <= num <= total, "Invalid source")
            if num == dest and source == "all":
                continue
            require(num != dest, "Self link")
            page = writer.pages[num - 1]
            w, h = page_size(page)
            x, y, bw, bh = map(float, rule["rect"])
            require(
                min(x, y) >= 0 and min(bw, bh) > 0 and x + bw <= w and y + bh <= h,
                "Link out of bounds",
            )
            x += float(page.mediabox.left)
            y = float(page.mediabox.top) - y
            rect = (x, y - bh, x + bw, y)
            for entry in page["/Annots"] if "/Annots" in page else []:
                ann = entry.get_object()
                if "/Rect" in ann:
                    l, b, r, t = map(float, ann["/Rect"])
                    require(
                        min(r, x + bw) <= max(l, x) or min(t, y) <= max(b, y - bh),
                        "Overlapping annotations",
                    )
            writer.add_annotation(num - 1, Link(rect=rect, target_page_index=dest - 1))
            locations.append((num, len(page["/Annots"]) - 1, dest))
            seen.add(dest)
    require(locations, "No links created")
    with stage(a.out) as out:
        doc = open_pdf(save(writer, out, "linked.pdf"))
        for num, index, dest in locations:
            target = doc.pages[num - 1]["/Annots"][index].get_object()["/Dest"][0]
            require(
                target.idnum == doc.pages[dest - 1].indirect_reference.idnum,
                "Broken internal link",
            )
    return dict(pages=total, links=len(locations), target_pages=sorted(seen))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(required=True)
    for fn in (personalize, impose, navigate):
        cmd = sub.add_parser(fn.__name__)
        cmd.set_defaults(fn=fn)
        cmd.add_argument("pdf", type=Path)
        cmd.add_argument("out", type=Path)
        if fn == personalize:
            methods = cmd.add_mutually_exclusive_group(required=True)
            methods.add_argument("--words", type=Path)
            methods.add_argument("--csv", type=Path)
            cmd.add_argument("--field", default="name")
            cmd.add_argument("--font", type=Path)
            cmd.add_argument("--embed", action="store_true")
            cmd.add_argument("--ink", default="#222222")
            cmd.add_argument("--max-size", type=positive, default=42)
            cmd.add_argument("--minimum", type=positive, default=12)
            cmd.add_argument("--ppi", type=positive, default=300)
            cmd.add_argument(
                "--box",
                type=nonnegative,
                nargs=4,
                required=True,
                help="Left top width height in points",
            )
        elif fn == impose:
            cmd.add_argument(
                "--sheet",
                type=positive,
                nargs=2,
                required=True,
                help="Width height in inches",
            )
            cmd.add_argument("--margin", type=nonnegative, default=0.25)
            cmd.add_argument("--gap", type=nonnegative, default=0.125)
        else:
            cmd.add_argument("--map", required=True, type=Path)
    return run(p, lambda a: a.fn(a))


if __name__ == "__main__":
    raise SystemExit(main())

"""Extract transparent components, compose lettering and trace an original display font."""

import argparse
import math
import re
import unicodedata
from pathlib import Path

from measure import count
from studio import read_json, require, rows, run, stage, write_json


def split(a):
    from PIL import Image

    source = Image.open(a.sheet).convert("RGBA")
    require(source.getchannel("A").getextrema()[0] == 0, "Need a transparent source")
    labels = (
        read_json(a.labels)
        if a.labels
        else list(unicodedata.normalize("NFC", a.alphabet))
    )
    require(
        isinstance(labels, list)
        and labels
        and all(isinstance(t, str) and t.strip() for t in labels)
        and len(set(labels)) == len(labels),
        "Provide distinct nonempty labels in reading order",
    )
    cols = a.columns
    width, height = source.size
    nrows = math.ceil(len(labels) / cols)
    review = []
    pieces = []
    if a.grid:
        for i in range(nrows * cols):
            y, x = divmod(i, cols)
            rect = (
                x * width // cols,
                y * height // nrows,
                (x + 1) * width // cols,
                (y + 1) * height // nrows,
            )
            part = source.crop(rect)
            bounds = (
                part.getchannel("A")
                .point(lambda v: 255 if v >= a.threshold else 0)
                .getbbox()
            )
            if i >= len(labels):
                require(not bounds, "Extra populated grid cell")
                continue
            require(bounds, f"Cell {i + 1} is empty")
            if 0 in bounds[:2] or bounds[2] == part.width or bounds[3] == part.height:
                review.append(f"Cell {i + 1} touches its edge")
            pieces.append(part.crop(bounds))
    else:
        import cv2
        import numpy as np

        alpha = np.asarray(source.getchannel("A"))
        _, ids, stats, centers = cv2.connectedComponentsWithStats(
            (alpha >= a.threshold).astype("uint8")
        )
        found = [i for i in range(1, len(stats)) if stats[i, 4] >= a.min_area]
        require(
            len(found) == len(labels),
            f"Found {len(found)} components for {len(labels)} labels. Check order, area or grid mode",
        )
        found.sort(key=lambda i: centers[i, 1])
        for start in range(0, len(labels), cols):
            row = sorted(found[start : start + cols], key=lambda i: centers[i, 0])
            for i in row:
                x, y, w, h, _ = map(int, stats[i])
                if min(x, y, width - x - w, height - y - h) == 0:
                    review.append(f"Item {len(pieces) + 1} touches the sheet edge")
                part = source.crop((x, y, x + w, y + h))
                mask = cv2.dilate(
                    (ids[y : y + h, x : x + w] == i).astype("uint8"),
                    np.ones((3, 3), np.uint8),
                )
                part.putalpha(Image.fromarray(mask * alpha[y : y + h, x : x + w]))
                pieces.append(part)
    with stage(a.out) as out:
        index = {}
        for i, (label, piece) in enumerate(zip(labels, pieces), 1):
            file = f"part-{i:03}.png"
            piece.save(out / file)
            index[label] = file
        write_json(out / "parts.json", index)
    return {
        "extracted": len(index),
        "review": review,
        "required": "Inspect each label against the source before use",
    }


def load_parts(root):
    from PIL import Image

    entries = read_json(root / "parts.json")
    parts = {}
    for key, path in entries.items():
        file = (root / path).resolve()
        require(
            file.is_relative_to(root.resolve()) and file.suffix.lower() == ".png",
            "Invalid component path",
        )
        parts[key] = Image.open(file).convert("RGBA")
    require(parts, "Empty component set")
    return parts


def strings(a):
    values = [r[a.field] for r in rows(a.csv)]
    if a.upper:
        values = [v.upper() for v in values]
    require(all(values), "Empty personalization field")
    return values


def inventory(a):
    values = strings(a)
    return {
        "rows": len(values),
        "unique_values": len(set(values)),
        "characters": "".join(sorted(set("".join(values)) - {" "})),
        "longest": max(map(len, values)),
    }


def compose(a):
    from PIL import Image

    values = strings(a)
    parts = load_parts(a.parts)
    require(
        all(len(k) == 1 for k in parts), "Lettering requires single-character labels"
    )
    missing = sorted(set("".join(values)) - {" "} - set(parts))
    require(not missing, "Missing characters " + repr("".join(missing)))
    require(
        0 <= a.gap <= 1 and 0 < a.min_height <= a.height,
        "Invalid spacing or minimum height",
    )
    manifest = []
    review = []
    with stage(a.out) as out:
        for number, value in enumerate(values, 1):

            def dimensions(h, value=value):
                return [
                    max(
                        1,
                        round(
                            h
                            * (
                                0.40
                                if ch == " "
                                else parts[ch].width / parts[ch].height
                            )
                        ),
                    )
                    for ch in value
                ]

            def length(h, value=value, dimensions=dimensions):
                return sum(dimensions(h)) + round(h * a.gap) * (len(value) - 1)

            lo, hi = 0, min([a.height] + [parts[c].height for c in value if c != " "])
            while lo < hi:
                mid = (lo + hi + 1) // 2
                if length(mid) <= a.width:
                    lo = mid
                else:
                    hi = mid - 1
            require(lo > 0, f"Row {number} cannot fit")
            if lo < a.min_height:
                review.append(f"Row {number} below minimum cap height")
            picture = Image.new("RGBA", (length(lo), lo))
            x = 0
            places = []
            for ch, w in zip(value, dimensions(lo)):
                if ch != " ":
                    picture.alpha_composite(
                        parts[ch].resize((w, lo), Image.Resampling.LANCZOS), (x, 0)
                    )
                    places.append(dict(label=ch, rect=[x, 0, w, lo]))
                x += w + round(lo * a.gap)
            file = f"word-{number:04}.png"
            picture.save(out / file)
            manifest.append(
                dict(row=number, file=file, size=list(picture.size), letters=places)
            )
        write_json(out / "placements.private.json", manifest)
    return dict(
        outputs=len(manifest),
        min_height=min(i["size"][1] for i in manifest),
        review=review,
    )


def font(a):
    import cv2
    import numpy as np
    from fontTools.fontBuilder import FontBuilder
    from fontTools.pens.ttGlyphPen import TTGlyphPen
    from fontTools.ttLib import TTFont

    require(
        re.fullmatch("[a-zA-Z][a-zA-Z0-9 ]{1,40}", a.family),
        "Use an original ASCII family name",
    )
    require(
        a.original, "Confirm original or authorized source outlines with --original"
    )
    parts = load_parts(a.parts)
    require(
        all(len(k) == 1 and k.isprintable() and not k.isspace() for k in parts),
        "One visible character per glyph",
    )
    pen = TTGlyphPen(None)
    for pt in [(60, 0), (60, 700), (440, 700), (440, 0)]:
        (pen.moveTo if pt == (60, 0) else pen.lineTo)(pt)
    pen.closePath()
    glyphs = {".notdef": pen.glyph(), "space": TTGlyphPen(None).glyph()}
    metrics = {".notdef": (500, 60), "space": (340, 0)}
    mapping = {32: "space"}
    for ch, im in parts.items():
        mask = (np.asarray(im.getchannel("A")) >= a.threshold).astype("uint8")
        contours, _ = cv2.findContours(mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
        pen = TTGlyphPen(None)
        scale = 700 / max(1, im.height - 1)
        require(im.width * scale < 8000, "Glyph too wide")
        left, right = 10000, 0
        for contour in contours:
            if abs(cv2.contourArea(contour)) < max(2, im.width * im.height * 0.0008):
                continue
            pts = cv2.approxPolyDP(contour, max(0.7, im.height * 0.004), True).reshape(
                -1, 2
            )
            if len(pts) < 3:
                continue
            # Flip image coordinates and wind outer TrueType contours clockwise.
            for i, (x, y) in enumerate(reversed(pts)):
                point = (45 + round(int(x) * scale), 700 - round(int(y) * scale))
                left = min(left, point[0])
                right = max(right, point[0])
                (pen.moveTo if i == 0 else pen.lineTo)(point)
            pen.closePath()
        require(right > 0, f"Empty outline for {ch}")
        name = f"u{ord(ch):05X}"
        mapping[ord(ch)] = name
        if a.smallcaps and ch.isascii() and ch.isupper() and ch.lower() not in parts:
            mapping[ord(ch.lower())] = name
        glyphs[name] = pen.glyph()
        metrics[name] = (right + 45, left)
    fb = FontBuilder(1000, isTTF=True)
    fb.setupGlyphOrder(list(glyphs))
    fb.setupCharacterMap(mapping)
    fb.setupGlyf(glyphs)
    fb.setupHorizontalMetrics(metrics)
    fb.setupHorizontalHeader(ascent=830, descent=-170)
    fb.setupOS2(
        sTypoAscender=830,
        sTypoDescender=-170,
        usWinAscent=830,
        usWinDescent=170,
        sCapHeight=700,
        fsType=0,
    )
    fb.setupNameTable(
        {
            "familyName": a.family,
            "styleName": "Regular",
            "fullName": a.family + " Regular",
            "psName": a.family.replace(" ", "") + "-Regular",
            "version": "Version 1.000",
        }
    )
    fb.setupPost()
    with stage(a.out) as out:
        file = out / "Display.ttf"
        fb.save(file)
        with TTFont(file) as check:
            require(
                set(check.getBestCmap()) == set(mapping), "Character mapping changed"
            )
    return {
        "glyphs": len(parts),
        "format": "Single-color cap-height TTF proof",
        "test": "Inspect counters, spacing and recipient font access",
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    cmds = p.add_subparsers(required=True)
    for fn in (inventory, split, compose, font):
        sub = cmds.add_parser(fn.__name__, description=fn.__doc__)
        sub.set_defaults(fn=fn)
        if fn in (inventory, compose):
            sub.add_argument("csv", type=Path)
            sub.add_argument("--field", default="name")
            sub.add_argument("--upper", action="store_true")
        if fn in (font, compose):
            sub.add_argument("parts", type=Path)
        if fn in (split, font):
            sub.add_argument("--threshold", type=int, default=100)
        if fn is split:
            sub.add_argument("sheet", type=Path)
            labels = sub.add_mutually_exclusive_group(required=True)
            labels.add_argument("--alphabet")
            labels.add_argument("--labels", type=Path)
            sub.add_argument("--columns", type=count, required=True)
            sub.add_argument("--min-area", type=count, default=100)
            sub.add_argument("--grid", action="store_true")
        if fn is compose:
            sub.add_argument("--width", type=count, required=True)
            sub.add_argument("--height", type=count, required=True)
            sub.add_argument("--min-height", type=count, default=1)
            sub.add_argument("--gap", type=float, default=0.07)
        if fn is font:
            sub.add_argument(
                "--original",
                action="store_true",
                help="I control the rights to form and embed this font",
            )
            sub.add_argument("--family", required=True)
            sub.add_argument(
                "--smallcaps",
                action="store_true",
                help="Map lowercase ASCII to capitals",
            )
        if fn is not inventory:
            sub.add_argument("out", type=Path)

    def dispatch(a):
        require(
            1 <= getattr(a, "threshold", 1) <= 255, "Alpha threshold must be 1 to 255"
        )
        return a.fn(a)

    return run(p, dispatch)


if __name__ == "__main__":
    raise SystemExit(main())

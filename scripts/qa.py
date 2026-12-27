"""Local Canva proof checks. Never visit links or print link destinations."""
import argparse
from pathlib import Path
from itertools import combinations
import json
import math
import re
from urllib.parse import urlsplit
from measure import emit


def check(condition, message):
    if not condition:
        raise ValueError(message)


def contrast(a, r):
    def light(color):
        check(re.fullmatch(r"#[0-9a-fA-F]{6}", color), "Expected #RRGGBB")
        def linear(v):
            return v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4
        return sum(w * linear(int(color[i:i+2], 16) / 255)
                   for w, i in zip((.2126, .7152, .0722), (1, 3, 5)))
    low, high = sorted([light(a.ink), light(a.ground)])
    ratio = (high + .05) / (low + .05)
    check(1 <= a.minimum <= 21, "Expected minimum from 1 to 21")
    r.update(contrast=round(ratio, 3), minimum=a.minimum)
    if ratio < a.minimum:
        r["review"].append("Color contrast below target")


def transparency(a, r):
    from PIL import Image
    with Image.open(a.image) as image:
        alpha = image.convert("RGBA").getchannel("A")
        pixels = alpha.histogram()
        r.update(size=list(image.size), transparent_pixels=pixels[0], opaque_pixels=pixels[255])
        if alpha.getbbox() is None:
            r["review"].append("No visible content")
        elif not pixels[0]:
            r["review"].append("No fully transparent pixels")
        else:
            left, top, right, bottom = alpha.getbbox()
            if left == 0 or top == 0 or right == image.width or bottom == image.height:
                r["review"].append("Artwork touches edge, check for clipping")


def compare(a, r):
    from PIL import Image, ImageChops, ImageOps
    def load(path):
        with Image.open(path) as im:
            im = ImageOps.exif_transpose(im).convert("RGBA")
            return Image.alpha_composite(Image.new("RGBA", im.size, "white"), im).convert("RGB")
    check(0 <= a.delta <= 255 and 0 <= a.limit <= 100, "Invalid thresholds")
    x, y = load(a.before), load(a.after)
    r.update(before=list(x.size), after=list(y.size))
    if x.size != y.size:
        if not a.align or abs(x.width * y.height / (y.width * x.height) - 1) > .005:
            r["review"].append("Different dimensions, compare matching page bounds")
            return
        size = min((x.size, y.size), key=lambda s: s[0]*s[1])
        x, y = (im.resize(size, Image.Resampling.LANCZOS) for im in (x, y))
        r["normalized_px"] = list(size)
    red, green, blue = ImageChops.difference(x, y).split()
    mask = ImageChops.lighter(ImageChops.lighter(red, green), blue).point(
        lambda n: 255 if n > a.delta else 0)
    percent = 100 * mask.histogram()[255] / (x.width * x.height)
    r.update(changed_percent=round(percent, 5), changed_bounds=mask.getbbox(),
             delta=a.delta, limit_percent=a.limit)
    if percent > a.limit:
        r["review"].append("Compare changed areas against the approved proof")


def layout(a, r):
    data = json.loads(a.file.read_text(encoding="utf8"))
    w, h = data["size"]
    margin = data.get("margin", 0)
    check(w > 0 and h > 0 and 0 <= margin < min(w,h)/2, "Invalid page or margin")
    boxes = {}
    for item in data["boxes"]:
        name = item["id"]
        x, y, width, height = item["rect"]
        check(name and name not in boxes and width > 0 and height > 0 and
              all(math.isfinite(v) for v in (x,y,width,height,w,h)), "Invalid box")
        boxes[name] = (x,y,x+width,y+height)
        if min(x,y,w-x-width,h-y-height) < margin:
            r["review"].append(f"{name} crosses safe margin")
    check(boxes, "No boxes")
    r["boxes"] = len(boxes)
    for first, second in combinations(boxes, 2):
        l,t,u,b = boxes[first]
        x,y,z,q = boxes[second]
        if min(u,z) > max(x,l) and min(b,q) > max(t,y):
            r["review"].append(f"Possible overlap of {first} and {second}")


def package(a, r):
    manifest = json.loads(a.manifest.read_text(encoding="utf8"))
    expected = manifest["files"]
    check(a.folder.is_dir() and not a.folder.is_symlink(), "Expected a real folder")
    check(isinstance(expected,list) and expected and len(expected)==len(set(expected)),
          "Provide a nonempty list of distinct relative file paths")
    for name in expected:
        check(isinstance(name,str) and name and not name.startswith("/") and
              "\\" not in name and all(p and not p.startswith(".") for p in name.split("/")),
              "Unsafe manifest path")
    files = {}
    for f in a.folder.rglob("*"):
        key = f.relative_to(a.folder).as_posix()
        if f.is_symlink():
            r["review"].append("Remove symbolic link")
        elif f.is_file():
            files[key] = f.stat().st_size
    r["count"] = len(files)
    r["bytes"] = sum(files.values())
    for key in sorted(set(expected) - files.keys()):
        r["review"].append(f"Missing {key}")
    extra = files.keys() - set(expected)
    if extra:
        r["review"].append(f"{len(extra)} unexpected files, inspect privately")
    if len(files) > manifest.get("max_files", math.inf):
        r["review"].append("Too many files")
    if len({f.casefold() for f in files}) != len(files):
        r["review"].append("Case-insensitive name collision")
    for key in sorted(files.keys() & set(expected)):
        if not files[key] or files[key] > manifest.get("max_bytes_each", math.inf):
            r["review"].append(f"Check file size of {key}")


def links(a, r):
    import logging
    logging.getLogger("pypdf").disabled = True
    logging.disable(logging.CRITICAL)
    from pypdf import PdfReader
    reader = PdfReader(a.pdf)
    check(a.minimum >= 0 and len(reader.pages), "Invalid minimum or empty document")
    found = []
    for i, page in enumerate(reader.pages, 1):
        annotations = page.get("/Annots")
        for annot in annotations.get_object() if annotations else []:
            obj = annot.get_object()
            if obj.get("/Subtype") != "/Link":
                continue
            action = obj.get("/A")
            action = action.get_object() if action else {}
            if action.get("/S") == "/GoTo" or ("/Dest" in obj and not action):
                continue
            label = f"Page {i} link {len(found)+1}"
            uri = str(action.get("/URI",""))
            found.append(uri)
            url = urlsplit(uri)
            if (action.get("/S") != "/URI" or url.scheme != "https" or not url.hostname
                    or url.username is not None or re.search(r"\s", uri) or "/Next" in action):
                r["review"].append(f"{label} requires manual inspection")
            elif (url.hostname == "canva.com" or url.hostname.endswith(".canva.com")) and re.search(
                    r"/edit(?:/|$)", url.path, re.I):
                r["review"].append(f"{label} points to a Canva editor")
    r["external_links"] = len(found)
    if len(found) < a.minimum:
        r["review"].append("Missing external link annotations")
    if a.expected:
        expected = a.expected.read_text(encoding="utf8").splitlines()
        if sorted(found) != sorted(expected):
            r["review"].append("Destinations differ from approved list")
    r["scope"] = "Offline annotation check only. Test recipient access separately."


def main():
    p = argparse.ArgumentParser(description=__doc__)
    modes = p.add_subparsers(required=True)
    for func, fields in [(contrast, "ink ground"), (layout, "file"), (compare, "before after"),
                         (transparency, "image"), (links, "pdf"), (package, "folder manifest")]:
        sub = modes.add_parser(func.__name__)
        sub.set_defaults(fn=func)
        for field in fields.split():
            sub.add_argument(field, type=str if func is contrast else Path)
        if func is contrast:
            sub.add_argument("--minimum", type=float, default=4.5)
        if func is compare:
            sub.add_argument("--delta", type=int, default=24)
            sub.add_argument("--limit", type=float, default=0.5)
            sub.add_argument("--align", action="store_true")
        if func is links:
            sub.add_argument("--minimum", type=int, default=1)
            sub.add_argument("--expected", type=Path)
    args = p.parse_args()
    report = {"review": []}
    try:
        args.fn(args, report)
    except ImportError as exc:
        p.error(f"Missing optional dependency {exc.name}")
    except Exception as exc:
        p.error(f"Incomplete {args.fn.__name__} check ({type(exc).__name__}). Verify inputs.")
    return emit(report)


if __name__ == "__main__":
    raise SystemExit(main())

"""Plan sizes and track individual Canva deliverables in a private local record."""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from measure import emit

STEPS = {"pending": ["started"], "started": ["created", "pending", "blocked"],
         "created": ["checked", "blocked"], "checked": ["created"],
         "blocked": ["pending", "created"]}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def plan(doc, item):
    command = [sys.executable, str(Path(__file__).with_name("check-resolution.py"))]
    def measure(size, extra):
        args = [*command, "--size", *map(str, size), "--unit", item["unit"], *extra]
        run = subprocess.run(args, capture_output=True, text=True)
        require(run.returncode in (0, 1), "Invalid dimensions, units or PPI")
        return json.loads(run.stdout)
    args = []
    if item["unit"] != "px":
        args = ["--ppi", str(item["ppi"])]
    else:
        require("ppi" not in item and not item.get("bleed"), "No PPI or bleed for digital")
    report = measure(item["size"], args + (["--bleed", str(item["bleed"])] if item.get("bleed") else []))
    report["art"] = {}
    for n, use in enumerate(item.get("placements", []), 1):
        label = use["asset"]
        asset = doc["design"]["assets"][label]
        if asset.get("rights") != "confirmed":
            report["review"].append(f"{label} rights pending")
        if asset.get("vector"):
            continue
        if not asset.get("pixels"):
            report["review"].append(f"{label} pixels unknown")
            continue
        pixels = asset["pixels"]
        fit = use.get("fit", "cover")
        require(fit in ("cover", "contain"), "Invalid fit")
        if item["unit"] == "px":
            measure(use["frame"], [])
            measure(pixels, [])
            ratios = [v / d for v,d in zip(pixels, use["frame"])]
            ratio = (min if fit == "cover" else max)(ratios)
            info = {"scale": round(1/ratio, 4), "review": ["Upscaling"] if ratio < 1 else []}
        else:
            info = measure(use["frame"], [*args, "--pixels", *map(str,pixels), "--fit",fit])
        report["art"][f"{label}-{n}"] = info
        report["review"].extend(f"{label} {issue}" for issue in info["review"])
    return report


def persist(path, doc):
    require(not path.is_symlink(), "Refusing to replace a symlink")
    with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, delete=False, encoding="utf8") as f:
        tmp = Path(f.name)
        try:
            json.dump(doc, f, indent=2, allow_nan=False)
            f.write("\n")
            f.flush()
            os.fsync(f.fileno())
        except Exception:
            tmp.unlink(missing_ok=True)
            raise
    try:
        os.replace(tmp, path)
    finally:
        tmp.unlink(missing_ok=True)


def snapshot(doc, item):
    return {**{k: v for k, v in doc.items() if k not in ("items","progress")}, "item": item}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("record", type=Path)
    commands = p.add_subparsers(dest="cmd", required=True)
    commands.add_parser("plan")
    resume = commands.add_parser("resume")
    resume.add_argument("--private-details", action="store_true", help="Include last private note and design ID")
    step = commands.add_parser("mark")
    step.add_argument("id")
    step.add_argument("state", choices=STEPS)
    step.add_argument("--design-id")
    step.add_argument("--note", required=True)
    a = p.parse_args()
    try:
        if a.cmd == "mark":
            require(not a.record.resolve().is_relative_to(Path(__file__).resolve().parents[1]),
                    "Store private records outside the skill and repository")
        raw = a.record.read_bytes()
        doc = json.loads(raw)
        require(doc["schema"] == 1 and all(doc[k] for k in ("workspace", "version", "collection",
                "design", "buyer", "items")), "Incomplete project")
        items = {i["id"]: i for i in doc["items"]}
        require(len(items) == len(doc["items"]) and all(re.fullmatch(r"[A-Za-z0-9_-]+", k)
                for k in items), "Use unique simple item IDs")
        status = doc.setdefault("progress", {})
        require(set(status) <= set(items), "Missing recorded item, reconcile project")
        report = {"review": [], "items": {}}
        for key, item in items.items():
            if a.cmd == "plan":
                info = plan(doc, item)
                report["items"][key] = info
                report["review"].extend(f"{key} {v}" for v in info["review"])
                continue
            old = status.get(key, {})
            state = old.get("state","pending")
            stale = bool(old and old["spec"] != snapshot(doc, item))
            require(state in STEPS, "Invalid project state")
            if a.cmd == "resume":
                if a.private_details and old:
                    report.setdefault("private", {})[key] = old["history"][-1]
                report["items"][key] = "reconcile" if stale or state in ("started","blocked") else state
                if report["items"][key] == "reconcile":
                    report["review"].append(f"{key} verify remote state first")
                continue
            if key != a.id:
                continue
            require(a.note.strip() and not re.search(r"https?://|@",a.note,re.I),
                    "Provide a short private note without links or email")
            require(a.state in (["pending","created"] if stale else STEPS[state]), "Invalid transition")
            prev_id = old.get("design_id")
            design_id = a.design_id or prev_id
            if a.state in ("created","checked"):
                require(design_id and re.fullmatch(r"[A-Za-z0-9_-]+",design_id), "Provide stable design ID")
            require(not a.design_id or a.state == "created", "Set ID only on created")
            require(not prev_id or not a.design_id or prev_id == a.design_id,
                    "Reconcile existing ID before assigning a replacement")
            if a.state == "pending":
                design_id = None
            event = dict(state=a.state, design_id=design_id, note=a.note,
                         time=datetime.now(timezone.utc).isoformat())
            status[key] = dict(state=a.state, design_id=design_id, spec=snapshot(doc,item),
                               history=old.get("history", [])+[event])
            report["items"][key] = a.state
        if a.cmd == "mark":
            require(a.id in items, "Unknown item")
            require(a.record.read_bytes() == raw, "Record changed, reload before continuing")
            persist(a.record, doc)
        return emit(report)
    except (KeyError, ValueError, TypeError, AttributeError, OSError) as e:
        p.error(str(e) if type(e) is ValueError else "Invalid record or unavailable file")


if __name__ == "__main__":
    raise SystemExit(main())

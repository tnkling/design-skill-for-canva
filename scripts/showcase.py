"""Package verified Canva PNGs as an offline product proof, motion storyboard or event page."""

import argparse
import base64
from html import escape
from pathlib import Path

from measure import positive
from studio import read_json, require, run, stage


def build(a):
    from PIL import Image

    require(len(a.images) <= 30, "Use up to 30 approved pages per preview")
    front = []
    for index, path in enumerate(a.images, 1):
        require(path.stat().st_size <= 15_000_000, "Use a preview PNG under 15 MB")
        with Image.open(path) as im:
            require(
                im.format == "PNG" and not im.is_animated, "Provide a static PNG export"
            )
            im.verify()
        data = base64.b64encode(path.read_bytes()).decode("ascii")
        front.append(
            f'<figure><img src="data:image/png;base64,{data}" alt="Design proof {index}"></figure>'
        )
    title = escape(a.title)
    content = ""
    if a.event:
        schedule = read_json(a.event)
        for card in schedule:
            content += f"<details><summary>{escape(card['title'])}</summary><p>{escape(card['body'])}</p></details>"
    seconds = float(a.seconds)
    require(1 <= seconds <= 120, "Choose between 1 and 120 seconds per page")
    shell = (
        Path(__file__).resolve().parents[1] / "assets" / "showcase.html"
    ).read_text(encoding="utf-8")
    import re

    values = {
        "TITLE": title,
        "SECONDS": str(seconds),
        "MODE": a.mode,
        "ART": "".join(front),
        "CARDS": content,
    }
    html = re.sub(r"@@([A-Z]+)@@", lambda m: values[m.group(1)], shell)
    with stage(a.out) as out:
        (out / "proof.html").write_text(html, encoding="utf8")
    return {"pages": len(front), "mode": a.mode, "scope": "Private HTML preview only"}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("mode", choices=["print", "phone", "motion", "site"])
    p.add_argument("out", type=Path)
    p.add_argument("images", nargs="+", type=Path)
    p.add_argument(
        "--event", type=Path, help="JSON list of expandable title and body pairs"
    )
    p.add_argument("--seconds", type=positive, default=4)
    p.add_argument("--title", required=True)
    raise SystemExit(run(p, build))

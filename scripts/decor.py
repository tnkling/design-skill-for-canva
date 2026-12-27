"""Make standalone SVG tiles, repeat proofs and transparent frames for Canva."""

import argparse
import math
import re
from pathlib import Path

from measure import count
from studio import require, run, stage


def svg(w, h, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}">{body}</svg>\n'
    )


def generate(a):
    ink, ground = a.ink, a.ground
    require(
        all(re.fullmatch(r"#[a-fA-F0-9]{6}", s) for s in [ink, ground]), "Use #RRGGBB"
    )
    with stage(a.out) as dest:
        if a.mode == "frame":
            w, h = a.size
            require(0 < a.n <= 100 and min(w, h) >= 100, "Check count or dimensions")
            inset = min(w, h) * 0.045
            nw = a.n
            nh = max(1, round(a.n * h / w))
            require(nh <= 300, "Extreme aspect ratio")
            edge = f"M {inset} {inset} "
            for sign in [1, -1]:
                dx = sign * (w - 2 * inset) / nw
                dy = sign * (h - 2 * inset) / nh
                edge += f"q {dx / 2} {-sign * inset * 1.4} {dx} 0 " * nw
                edge += f"q {sign * inset * 1.4} {dy / 2} 0 {dy} " * nh
            body = f'<path fill="none" stroke="{ink}" stroke-width="{inset * 0.13}" d="{edge}Z"/>'
            body += f'<rect x="{inset * 1.35}" y="{inset * 1.35}" width="{w - 2.7 * inset}" height="{h - 2.7 * inset}" fill="none" stroke="{ink}" stroke-width="{inset * 0.045}"/>'
            (dest / "frame.svg").write_text(svg(w, h, body))
            return {"frame": [w, h], "type": "decorative overlay"}
        body = f'<rect width="200" height="200" fill="{ground}"/>'
        if a.mode == "gingham":
            for x in (0, 100):
                body += f'<rect x="{x}" width="50" height="200" fill="{ink}" opacity=".44"/>'
                body += f'<rect y="{x}" width="200" height="50" fill="{ink}" opacity=".44"/>'
        else:
            for x, y in [(50, 50), (150, 150)]:
                if a.mode == "dots":
                    body += f'<circle cx="{x}" cy="{y}" r="14" fill="{ink}"/>'
                else:
                    for n in range(8):
                        rad = math.pi * n / 4
                        cx, cy = x + 23 * math.sin(rad), y - 23 * math.cos(rad)
                        body += f'<ellipse cx="{cx}" cy="{cy}" rx="8" ry="14" transform="rotate({45 * n} {cx} {cy})" fill="{ink}"/>'
                    body += f'<circle cx="{x}" cy="{y}" r="7" fill="{ink}"/>'
        (dest / "tile.svg").write_text(svg(200, 200, body))
        require(1 <= a.n <= 16, "Choose 1 to 16 repeats per side")
        repeat = "".join(
            f'<g transform="translate({200 * i} {200 * j})">{body}</g>'
            for i in range(a.n)
            for j in range(a.n)
        )
        (dest / "repeat.svg").write_text(svg(200 * a.n, 200 * a.n, repeat))
        return {"tile": [200, 200], "repeats": a.n}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("mode", choices=("gingham", "dots", "daisy", "frame"))
    p.add_argument("out", type=Path)
    p.add_argument(
        "--size",
        nargs=2,
        type=count,
        default=[1000, 1400],
        help="Frame only, width and height",
    )
    p.add_argument("--n", type=count, default=6)
    p.add_argument("--ink", default="#B3313D")
    p.add_argument("--ground", default="#FFF7EA")
    raise SystemExit(run(p, generate))

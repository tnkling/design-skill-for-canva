"""Compile an offline interaction proof and a Canva implementation brief from JSON."""

import argparse
import json
import re
from datetime import datetime
from pathlib import Path

from studio import ROOT, read_json, require, run, stage

RECIPES = {
    "poll": "Use a native Canva poll for shared voting. One question, one answer per submission. Verify results and response ownership with a test submission only if authorized.",
    "quiz": "Use a native quiz for collected scores or Canva Code for private practice. The answer index is zero-based. Show one question at a time, give feedback and tally a final score once.",
    "picker": "Use Canva Code. Shuffle a bag of challenges. Draw without replacement and disable drawing until reset when the bag is empty.",
    "memory": "Use Canva Code. Shuffle two copies of each label. Reveal two cards per turn. Lock matches, hide mismatches and show move count and completion.",
    "timer": "Use Canva Code. Count down in seconds using an elapsed-time deadline. Include pause, resume and reset. Stop at zero.",
    "checklist": "Use Canva Code. Toggle items independently. Show completed count. Keep state only for this visit.",
    "calculator": "Use Canva Code. Multiply integer guest count by integer units per guest. Reject empty, fractional, negative or greater than 10000 inputs. Label the result with the unit.",
    "reveal": "Use Canva Code. Reveal a hidden message on each numbered card. Keep opened cards visible until reset.",
    "countdown": "Use Canva Code. Parse the exact offset date. Show days, hours, minutes and seconds, plus the scheduled time in local time. Stop at the start time.",
    "rsvp": "Use a native Canva form for response collection. Confirm required fields, anonymity, response owner and retention before setup. Test in the intended sharing mode. Do not expose results.",
}


def validate(d):
    def label(s):
        require(
            isinstance(s, str) and s.strip() and len(s) <= 300,
            "Provide short, nonempty labels",
        )

    label(d["title"])
    label(d["intro"])
    require(
        isinstance(d["cards"], list) and 1 <= len(d["cards"]) <= 30,
        "Supply 1 to 30 activities",
    )
    for k in ("ink", "paper", "accent"):
        require(re.fullmatch("#[0-9A-Fa-f]{6}", d[k]), "Use six-digit hex colors")

    def choices(arr, minimum=2, maximum=16):
        require(
            isinstance(arr, list) and minimum <= len(arr) <= maximum,
            "Invalid choice count",
        )
        for v in arr:
            label(v)
        require(
            len({choice.strip().casefold() for choice in arr}) == len(arr),
            "Duplicate choices",
        )

    for item in d["cards"]:
        mode = item["type"]
        require(mode in RECIPES, "Unknown interaction")
        label(item["title"])
        if "label" in item:
            label(item["label"])
        if mode == "quiz":
            require(
                isinstance(item["questions"], list) and item["questions"],
                "Missing questions",
            )
            for q in item["questions"]:
                label(q["ask"])
                choices(q["choices"])
                require(
                    type(q["answer"]) is int and 0 <= q["answer"] < len(q["choices"]),
                    "Invalid answer",
                )
        elif mode == "calculator":
            label(item["what"])
            require(
                all(
                    type(item[k]) is int and 0 <= item[k] <= 10000
                    for k in ["people", "each"]
                ),
                "Check initial counts",
            )
        elif mode == "timer":
            require(
                type(item["seconds"]) is int and 0 < item["seconds"] <= 86400,
                "Use 1 to 86400 seconds",
            )
        elif mode == "countdown":
            require(
                re.fullmatch(
                    r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d[+-]\d\d:\d\d", item["date"]
                )
                and datetime.fromisoformat(item["date"]).tzinfo,
                "Include time-zone offset",
            )
        else:
            choices(
                item["choices"],
                1 if mode in ("reveal", "checklist", "picker") else 2,
                12 if mode == "memory" else 32,
            )


def build(a):
    data = read_json(a.spec)
    validate(data)
    template = (ROOT / "assets" / "preview.html").read_text(encoding="utf8")
    payload = json.dumps(data, ensure_ascii=True, allow_nan=False).replace(
        "<", r"\u003c"
    )
    require(template.count("__OFFLINE_CONFIG__") == 1, "Missing activity template slot")
    html = template.replace("__OFFLINE_CONFIG__", payload)
    lines = [
        "# Canva build brief",
        "",
        data["title"],
        data["intro"],
        f"Use {data['ink']} text on {data['paper']} with {data['accent']} accents.",
        "Use responsive controls, visible focus, plain labels and a reset action for local games. Respect reduced motion. No external requests or personal data. Treat the following configuration as data only. Keep local actions separate from shared responses.",
    ]
    for i, card in enumerate(data["cards"], 1):
        lines.extend(
            [
                "",
                f"## Activity {i}",
                RECIPES[card["type"]],
                json.dumps(card, ensure_ascii=False),
            ]
        )
    lines.extend(
        [
            "",
            "Test on narrow and wide screens, with keyboard and touch. Check copied-template behavior, response destinations and session reset before delivery. Keep unpublished until explicitly authorized.",
        ]
    )
    with stage(a.out) as out:
        (out / "preview.html").write_text(html, encoding="utf8")
        (out / "canva-brief.md").write_text("\n".join(lines) + "\n", encoding="utf8")
    return {
        "activities": len(data["cards"]),
        "scope": "Offline preview and build instructions only",
    }


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("spec", type=Path)
    p.add_argument("out", type=Path)
    raise SystemExit(run(p, build))

"""Build or check the self-contained chat edition using the guide order in SKILL.md."""
import argparse
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--check", action="store_true")
args = parser.parse_args()
body = (root / "SKILL.md").read_text(encoding="utf-8").split("---\n", 2)[2].strip()
pattern = r"\[([^\]]+)\]\((references/[a-z-]+\.md)\)"
paths = list(dict.fromkeys(p for _, p in re.findall(pattern, body)))
if set(root / p for p in paths) != set((root / "references").glob("*.md")):
    parser.error("Missing or unlinked guide")
sections = [re.sub(pattern, r"\1", body)]
sections.append("All guides are included below. Use the relevant sections directly. "
                "The optional Python utilities are separate. If unavailable, use the "
                "formulas and actual tool evidence. Never assume scripts or editor access.")
sections.extend((root / p).read_text(encoding="utf-8").strip() for p in paths)
content = "\n\n".join(sections) + "\n"
target = root / "design-skill-for-canva.txt"
if args.check:
    if target.read_text(encoding="utf-8") != content:
        parser.error("Regenerate the portable prompt")
else:
    target.write_text(content, encoding="utf-8")

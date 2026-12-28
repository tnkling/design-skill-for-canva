"""Create a standalone install from the reviewed public file list and smoke-test the ZIP."""

import argparse
import re
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
NAME = "design-skill-for-canva"


def files():
    # Keep the release manifest in sync with the offline checker. Do not glob user work.
    import runpy

    checker = runpy.run_path(str(ROOT / "scripts/check-install.py"))
    items = checker["CORE"] + [f"scripts/{s}.py" for s in checker["SCRIPTS"]]
    entry = (ROOT / "SKILL.md").read_text(encoding="utf8")
    items += sorted(set(re.findall(r"\((references/[a-z-]+\.md)\)", entry)))
    return sorted(items)


def build(dest):
    if dest.resolve().is_relative_to(ROOT):
        raise ValueError("Choose a new release directory outside the checkout")
    dest.mkdir(parents=True, exist_ok=False)
    archive = dest / (NAME + ".zip")
    with ZipFile(archive, "x", compression=ZIP_DEFLATED) as package:
        for rel in files():
            path = ROOT / rel
            if path.is_symlink() or not path.resolve().is_relative_to(ROOT):
                raise ValueError(f"Unexpected file {rel}")
            package.write(path, NAME + "/" + rel)
    with TemporaryDirectory(prefix="Clean install ") as tmp:
        with ZipFile(archive) as package:
            package.extractall(tmp)
        folder = Path(tmp) / NAME
        subprocess.run(
            [
                sys.executable,
                "-B",
                "-E",
                "-S",
                str(folder / "scripts/check-install.py"),
            ],
            cwd=tmp,
            check=True,
        )
        for rel in files():
            if rel.endswith(".md"):
                path = folder / rel
                for target in re.findall(
                    r"\]\(([^ )]+)\)", path.read_text(encoding="utf8")
                ):
                    if target.startswith("https://"):
                        continue
                    filename, _, anchor = target.partition("#")
                    page = path.parent / filename if filename else path
                    if not page.is_file() or not page.resolve().is_relative_to(
                        folder.resolve()
                    ):
                        raise ValueError(f"Missing link {target} in {rel}")
                    if anchor:
                        headings = re.findall(
                            r"^#+ (.+)$", page.read_text(encoding="utf8"), re.M
                        )
                        anchors = {
                            re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-")
                            for h in headings
                        }
                        if anchor not in anchors:
                            raise ValueError(f"Missing heading {target} in {rel}")
        portable = NAME + ".txt"
        (dest / portable).write_bytes((folder / portable).read_bytes())
    print("Extracted ZIP and local links checked.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    build(parser.parse_args().output)

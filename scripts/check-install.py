"""Check a local installation without signing in, downloading or modifying anything."""

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CORE = """
docs/setup.md docs/examples.md docs/tools.md
SKILL.md README.md agents/openai.yaml LICENSE LICENSE-MIT SECURITY.md PRIVACY.md
DISCLAIMER.md CHANGELOG.md CONTRIBUTING.md requirements.txt design-skill-for-canva.txt
assets/preview.html assets/showcase.html examples/boxes.json examples/collection.json
examples/event.json examples/links.json examples/names.csv examples/package.json examples/party.json
""".split()
SCRIPTS = """
build-portable check-install check-resolution components decor experience library
measure paper preferences project qa showcase studio validate-pdf
""".split()
MEDIA = {
    "PIL.Image": "Pillow",
    "pypdf": "pypdf",
    "pypdfium2": "pypdfium2",
    "fontTools.ttLib": "fonttools",
    "reportlab.pdfgen.canvas": "reportlab",
    "numpy": "numpy",
    "cv2": "opencv-python-headless",
}


def call(*args):
    flags = ["-B"]
    if sys.flags.no_site:
        flags.append("-S")
    if sys.flags.ignore_environment:
        flags.append("-E")
    if sys.flags.no_user_site:
        flags.append("-s")
    result = subprocess.run(
        [sys.executable, *flags, *args], cwd=ROOT, capture_output=True, timeout=45
    )
    if result.returncode:
        raise ValueError(f"{args[0]} failed. Check for missing or mixed-version files.")
    return result.stdout


def core():
    required = CORE + [f"scripts/{name}.py" for name in SCRIPTS]
    missing = [name for name in required if not (ROOT / name).is_file()]
    if missing:
        raise ValueError("Missing files: " + ", ".join(missing))
    skill = (ROOT / "SKILL.md").read_text(encoding="utf8")
    version = re.search(r'^  version: "([0-9.]+)"$', skill, re.M)
    if not version or f"Community Edition {version[1]} " not in skill:
        raise ValueError("Check the version in SKILL.md")
    refs = set(re.findall(r"\((references/[a-z-]+\.md)\)", skill))
    for part in sorted(refs):
        if not (ROOT / part).is_file() or not (ROOT / part).read_bytes().strip():
            raise ValueError("Missing or empty guide: " + part)
    call("scripts/build-portable.py", "--check")
    data = json.loads(
        call(
            "scripts/check-resolution.py",
            "--size",
            "4",
            "6",
            "--unit",
            "in",
            "--ppi",
            "300",
        )
    )
    if data.get("frame_target_px") != [1200, 1800]:
        raise ValueError("The sample size calculation failed.")
    print(f"Core files OK. Design Skill for Canva {version[1]}, {len(refs)} guides.")
    print("Canva access, account permissions and browser control were not tested.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--media", action="store_true", help="Check optional media imports too"
    )
    args = parser.parse_args()
    if sys.version_info < (3, 10):
        print("Use Python 3.10 or newer for the local utilities.", file=sys.stderr)
        return 2
    try:
        core()
        if args.media:
            failures = []
            for module, package in MEDIA.items():
                try:
                    call("-c", "import " + module)
                except ValueError:
                    failures.append(package)
            if failures:
                print(
                    "Optional imports unavailable: " + ", ".join(failures),
                    file=sys.stderr,
                )
                print(
                    "See docs/tools.md and use the same Python environment.",
                    file=sys.stderr,
                )
                return 1
            print("Optional media imports OK.")
    except (OSError, ValueError, subprocess.TimeoutExpired) as err:
        print(f"Installation check failed. {err}", file=sys.stderr)
        print("Restore the full skill folder from the ZIP and retry.", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

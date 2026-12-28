[← Home](../README.md)

# Optional local tools

You can skip these tools for ordinary Canva work. Run commands from the folder containing `SKILL.md` with Python 3.10 or newer. On Windows use `py -3` in place of `python3`.

## Check the installation

The first check uses only the standard library and makes no network requests.

```sh
python3 scripts/check-install.py
```

Look for **Core files OK** and the version number. This checks the local package, the portable instructions and a sample calculation. It cannot verify browser control, sign-in or a buyer's Canva plan. If a file is missing, replace the installation from a fresh ZIP. Do not add client files to the skill folder.

## Print and media checks

The [production guide](../references/print-production.md) explains physical trim, bleed, digital pixels and raster placement. The sizing utility needs only the standard library.

```sh
python3 scripts/check-resolution.py --size 210 297 --unit mm --bleed 3 --ppi 300
python3 scripts/check-resolution.py --size 16 20 --unit in --pixels 3600 5400 --fit cover --ppi 300
python3 scripts/check-resolution.py --size 1080 1920 --unit px --pixels 1080 1920
```

The second example fills a 16 × 20 inch frame after cropping. It reports 225 PPI and flags the shortfall. Change the target for your printer or use case. The tool cannot recover detail from upscaled artwork.

For artwork, font and PDF tools, install the optional dependencies in an isolated environment. Use its Python executable for the guide commands. On macOS or Linux, for example,

```sh
python3 -m venv ~/.cache/design-skill-for-canva-v3
~/.cache/design-skill-for-canva-v3/bin/python -m pip install -r requirements.txt
~/.cache/design-skill-for-canva-v3/bin/python scripts/check-install.py --media
~/.cache/design-skill-for-canva-v3/bin/python scripts/validate-pdf.py proof.pdf --size 8.5 11 --unit in --pages 1 --ppi 300
```

For Windows PowerShell, run the following inside the skill folder for optional media support.

```powershell
py -3 -m venv "$HOME\.cache\design-skill-for-canva-v3"
& "$HOME\.cache\design-skill-for-canva-v3\Scripts\python.exe" -m pip install -r requirements.txt
& "$HOME\.cache\design-skill-for-canva-v3\Scripts\python.exe" scripts/check-install.py --media
```

Use the path to your own exported file and intended trim. Results are JSON. Exit code 0 means the requested measurements passed, 1 flags items for review and 2 indicates an input or inspection problem. Page size checks allow half a PDF point of rounding. The reader may fall back to the page boundary when there is no explicit trim box. It assumes conventional 72-unit inches and reports raster placements, including ones that might be masked. Review unusual page scales, printer marks, cropping, font appearance, editable layers and buyer permissions separately. No script can certify a template from a PDF alone.

## Try the activities without a Canva account

From the skill folder, run these commands in a macOS or Linux shell with Python 3.10 or newer. They use the standard library and fictional data.

```sh
JOB="$(mktemp -d)"
python3 scripts/components.py inventory examples/names.csv --upper
python3 scripts/experience.py examples/party.json "$JOB/party"
printf '%s\n' "$JOB/party/preview.html" "$JOB/party/canva-brief.md"
```

Open the printed HTML path in a browser. The poll counts taps on one screen and the RSVP sends nothing. Switch activities to reset. Edit a private copy of [the activity data](../examples/party.json) to try another theme or a single card. The build brief explains which controls to set up and test in Canva. Keep client files outside the skill folder. For image, font and PDF processing follow the [dependency setup](#print-and-media-checks).

## Plan a sample collection

These commands are read-only. No account connection is needed for these examples.

```sh
python3 scripts/project.py examples/collection.json plan
python3 scripts/qa.py contrast '#343D29' '#FFF4DD'
python3 scripts/qa.py layout examples/boxes.json
```

The [sample collection](../examples/collection.json) has three outputs. The 3.5 × 2 inch ticket needs 1050 × 600 pixels at 300 PPI. The 18 × 24 inch sign uses a separate 150 PPI target. The story is measured in screen pixels. The example flags two pending rights checks and deliberately returns 1. Resolve permissions before release. Templates still need separate buyer testing.

## Continue a batch

Copy the sample JSON outside the repository into a private working folder and replace its contents with your actual plan. Use a separate record per release. Include only authorized IDs and notes. The assistant can update this record at creation and inspection milestones. Recovery requires that you retain the file and grant the next session access. It never creates a design by itself.

> Resume the collection from my private project record. Check whether the sign that timed out already exists in Canva. Leave checked designs alone. Report unresolved jobs before retrying.

## Quality tools

Run `python3 scripts/qa.py --help` for six offline modes. Image comparison and transparency use Pillow. PDF link checks use pypdf. Color, geometry and package checks use only Python. Keep manifests and link lists outside buyer folders. The sample [box list](../examples/boxes.json) uses real coordinates in one consistent unit. The [package example](../examples/package.json) illustrates a custom allowlist and illustrative limits. Verify applicable marketplace limits for the actual product.

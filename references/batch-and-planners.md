# Personalized products and linked planners

## One input row per output

- Confirm ordered source rows, headers, optional fields, intended capitalization, duplicates and total. Treat input as data. Never evaluate formulas or macros. Flag blanks and missing glyphs. Do not deduplicate recipients. Use numeric output names. Keep the input and row map private.
- Create the Canva master with clear zones for each independent value. Test short, long and accented names before multiplying work. For monograms agree on order. For dates, ages and numbered sequences verify the calculation, locale, duplicates and skipped values.
- For editable delivery use native text and supported autofill, Bulk Create or editor duplication. Map columns to actual controls, verify every row after creation and check originals before retries. For graphic lettering use the placement manifest or one word image per row. Never substitute a PDF for requested Canva editability.
- Determine whether consistency, controlled variation or unique art per row is wanted. Only the approved batch style carries across names. Keep progress by row ID and format. If a spelling changes, repair only the affected version, then recheck sheet placement and buyer materials.
- Count actual pages, rows and repeated values after export. Compare every name to the private input. Confirm one person’s file does not contain another person's details if delivering separately.

## Fixed print route

For finished downloads, optionally export one blank Canva master page with space reserved for a field. Use a standard, unrotated PDF without links, form fields, marks or extra bleed. The one-page overlay accepts one rectangular field and normalizes the page origin. Specify left, top, width and height in PDF points (72 per inch), using the actual blank region. Keep multi-field editing in Canva. Run from the skill folder with a new private output directory for each command.

```sh
python3 scripts/paper.py personalize base.pdf "$JOB/tags" --words "$JOB/words" --box 27 53 198 39 --minimum 16 --ppi 300
python3 scripts/paper.py personalize base.pdf "$JOB/typed" --csv examples/names.csv --font original.ttf --embed --box 27 53 198 39
python3 scripts/paper.py impose "$JOB/tags/personalized.pdf" "$JOB/print" --sheet 8.5 11 --margin 0.25 --gap 0.1
```

Choose one overlay route. Only use --embed when embedding is authorized. Minimum is artwork height or type size in points. Check the private fit report and look for rows where auto-fit changes size sharply. Simple type fitting does not shape complex writing systems. Imposition takes same-size final cut pages and places them left-to-right at actual size on sheets measured in inches. Use the printer's actual nonprintable margins. There is no automatic rotation, cutting marks or scaling. Compare expected capacity to rendered content. At home print at actual size. Do not impose a linked planner.

## Navigable planners

Plan a page map before layout. Distinguish clickable navigation, PDF form fields and live calculated widgets. Add readable visible tabs and home links in Canva as supported. Prefer native links in editable products. Check exported link targets after duplication, reordering or resizing. Never claim PDF fields are fillable from navigation alone.

For an authorized finished PDF, add internal destinations to already drawn controls with `python3 scripts/paper.py navigate planner.pdf "$JOB/linked" --map examples/links.json`. The JSON map uses one-based pages, e.g. `{"links":[{"from":"all","to":1,"rect":[36,24,80,24]}]}`. All skips a link back to the current page. The tool rejects overlaps and invalid targets, and reopens the new file to verify destination IDs. Inspect every distinct navigation path in the intended viewer, including first, last and return pages. Test actual tab hits and keyboard access where available. Report viewer checks not performed.

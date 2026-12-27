# Choose dimensions and verify production

## Decide per deliverable

1. Honor explicit dimensions, orientation and units. On an existing design preserve them unless resizing is requested. Confirm material conflicts such as a requested crop that removes essential content. Never silently convert pixels into inches.
2. Otherwise identify the final use and limiting constraint. Use the specified printer, envelope, frame, device, platform, available paper or binding first. Check current platform or vendor guidance when needed. Infer region from the brief or project, never from a machine path. Ask only if an unresolved constraint would materially change usefulness. Otherwise choose a defensible size, explain why in one sentence and proceed.
3. Distinguish the finished cut size from the parent sheet, mockup and listing image. For home printing check printable margins, gutters and cutting room before imposing multiple copies. For folded cards distinguish open and closed dimensions. Allow space for holes or binding. Avoid imposing when only a single trimmed file is requested.
4. For a collection choose independently per item. Create variants only within the requested scope. Match orientation to content and available space. Reflow at different aspect ratios, then verify each. For a phone-only product prefer portrait screen dimensions in pixels and skip print PPI unless printing is also promised.

## Starting points when the brief is silent

| Use | Possible choice and reason |
| --- | --- |
| Mailed invitation or thank-you | Choose to fit the intended envelope, e.g. a 5 × 7 inch invitation for a US A7 envelope or a 4 × 6 inch flat thank-you. ISO A7 paper is different. |
| Event ticket or business card | For compact US handouts try 3.5 × 2 inches landscape. Increase space for handwriting or local print specifications. |
| Planner or worksheet | US Letter for US home printers, A4 for ISO paper or A5 for a compact insert. Use landscape for wide schedules. |
| Welcome sign | Match the frame or easel, e.g. 18 × 24 or 24 × 36 inches. Check reading distance and vendor requirements. |
| Wall art | Match a requested frame. For multi-ratio bundles group 2:3, 3:4, 4:5, ISO A and 11:14 separately when relevant. Test the largest marketed size per ratio and check smaller crops. |
| Mobile, web or social | Match the specific placement. A full-screen phone layout might use 1080 × 1920 px. Confirm platform crops, safe areas and current specifications before promising compatibility. |

## Resolution

For print, follow the printer's target. When unspecified use 300 PPI as a planning target for close viewing, not a universal requirement. For distant large formats use vendor guidance or clearly mark the working target as provisional. Compute each raster at actual placement, including bleed. Required pixels per axis equal printed inches times target PPI, rounded up. Effective PPI equals source pixels divided by full placed inches before clipping. Use the lower axis. For a proportional full-frame crop use the lower of source width/frame width and source height/frame height in inches. Check additional zoom separately. Native text and vector paths have no fixed raster PPI. Check raster effects separately.

When local scripts are available, resolve paths from the installed skill directory. Run only on authorized files. Example commands use sample parameters, never production defaults.

```sh
python3 scripts/check-resolution.py --size 210 297 --unit mm --ppi 300 --bleed 3
python3 scripts/check-resolution.py --size 4 6 --unit in --ppi 300 --pixels 1600 1800 --fit cover
python3 scripts/validate-pdf.py proof.pdf --size 210 297 --unit mm --pages 2 --ppi 300
```

Use --pixels with --size and --unit px for exact screen dimensions. For print use actual source pixels with cover or contain and the placed frame size. Bleed is per edge in the same unit. The PDF utility uses optional pypdfium2. Use an available environment or the installed ~/.cache/design-skill-for-canva-v2/bin/python if present. When unavailable use equivalent PDF inspection tools or manual calculations and disclose missing evidence. Never install software into a customer's project automatically.

The PDF report measures displayed page and trim dimensions, page count and image placements. With printer marks check trim against the order and separately verify bleed, visible edges and marks. If no trustworthy trim exists flag manual review. Treat low PPI as a warning requiring investigation. A print preset, upscaling or a successful script alone cannot establish visual quality. For unconventional scaling, rasterized type, clipping masks or skewed imagery verify against a rendered proof.

The utilities report JSON. Exit 0 means the measured checks passed, 1 means inspect the review list, and 2 means invalid input, missing dependency or incomplete analysis. Never treat missing output as success.

## Produce and inspect

- Confirm source, pages, target dimensions, units and intended use. Use Canva's copy-and-resize option or resize tool that preserves the source. If unavailable, create a correctly sized design and copy editable elements when supported. Explain unavailable features. Never silently stretch, rasterize or overwrite the master.
- Check each aspect ratio separately. Reflow type and margins, adjust crops and inspect every changed page. For export only, preserve the design and use Canva's download controls or supported export tool.
- Use PDF Standard for lightweight screen delivery and PDF Print for print-oriented files unless specified otherwise. Follow the printer's requirements for bleed, marks, color profile and flattening. Avoid automatic crop marks for home printing. Report unavailable settings. Do not assume an export preset guarantees adequate image resolution.
- Name files by product, size and format. Open each delivered export, verify page count, order, dimensions, orientation, appearance, file size and any links. Account for bleed and marks when checking trim size. If inspection is limited, say exactly what remains unverified.

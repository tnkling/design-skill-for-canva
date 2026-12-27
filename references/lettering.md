# Illustrated lettering and typeable fonts

Choose based on what the buyer must change. Label each output honestly.

- Native text for arbitrary buyer typing. Prefer a verified available Canva font and supported effects. Check access after duplication, including styles, accents and numeral forms.
- Illustrated glyphs for embroidery, balloon, clay, floral, glitter or stitched art. The buyer may rearrange separate graphics or replace one complete name graphic. A PNG word is fixed artwork. Never promise keyboard editing of a picture.
- A single-color TrueType display proof for original silhouette lettering where actual typing is needed. Texture, shadows and multicolor stitching do not survive this conversion. Establish font rights and eligibility before any upload. Do not trace proprietary typefaces or distribute someone else's outlines. Never upload a font to a shared Brand Kit without explicit permission.

## Produce a sheet

1. Normalize names to NFC, preserve duplicate rows, capitalization, accented letters, spaces and punctuation. Apply an all-caps treatment only when intended. Inventory the necessary characters locally. Do not send names to an image provider. For plain chat, derive the character set from authorized data without exposing it externally.
2. Supply the image generator only the required glyph list and visual brief. Ask for an evenly spaced rectangular sheet, one isolated upright symbol per cell, true alpha background including counters, uniform cap height and angle, and generous transparent gutters. Specify the exact reading order. Split into smaller sheets when the available resolution cannot support the largest placement. Check every glyph visually for missing strokes, false letters, cropped edges and counter shapes.
3. Extract connected shapes when each symbol is a single piece. For separated dots, accents, apostrophes or decorative additions use an aligned grid with --grid. For simple assets use --labels with an ordered JSON string array in place of --alphabet. A count match does not prove correct reading order. Inspect parts.json and correct labels or regenerate suspect cells.
4. Compose illustrated words to the actual field width and height in pixels. Width fitting preserves proportions and never enlarges source glyphs. The compositor is intended for upright cap-height shapes. For mixed baselines, connected scripts, small punctuation, combining marks or unsupported characters, use verified native typography, individual positioning or a custom proof instead. Manual review is necessary for tracking, pair spacing and optical centering.

```sh
python3 scripts/components.py inventory examples/names.csv --upper
python3 scripts/components.py split sheet.png "$JOB/parts" --alphabet ABCDEFGHIJKLMNOPQRSTUVWXYZ1234 --columns 6 --min-area 800
python3 scripts/components.py compose examples/names.csv "$JOB/parts" "$JOB/words" --upper --width 825 --height 150 --min-height 74
python3 scripts/components.py font "$JOB/parts" "$JOB/font" --family "My Original Caps" --original --smallcaps
```

Here --min-area is a sheet-specific connected pixel threshold. Use a smaller value for small components. The illustrated output includes numbered files and a private placement map. Rebuild from the individual PNGs using relative positions for movable graphics, or place the numbered word on each Canva page. Keep the map private since it can reveal names. If typed personalization is also needed, deliver a separate, verified text version.

The optional font command traces alpha into straight outline segments with simple spacing. The --original flag confirms rights to make and embed the font. The --smallcaps option maps ASCII lowercase input to full-height capitals. Inspect counters, ascenders, kerning, unsupported characters and a printed specimen. Treat it as a proof, with no automatic installation, upload, font licensing or compatibility claim.

See [Canva font uploads](https://www.canva.com/help/upload-fonts/) and [outside-team access](https://www.canva.com/help/cant-edit-shared-design/). When buyer access is uncertain keep a native-font alternative and flag the dependency.

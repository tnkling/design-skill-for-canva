# Check the actual Canva proofs

Apply only relevant checks with authorized local inputs. Scripts run from the installed folder with Python. Use the configured virtual environment when available. Return code 0 means measured checks passed, 1 flags review, and 2 means incomplete or invalid input. Treat missing inputs, tools or output as unverified. Scripts cannot read Canva accounts. Use the following manual equivalents in plain chat. Never infer missing geometry or a buyer entitlement from appearance.

| Command following python3 scripts/qa.py | Purpose and limits |
| --- | --- |
| contrast '#343D29' '#FFF4DD' --minimum 4.5 | Measure two solid sRGB colors. On a textured surface check several weak points using actual composited colors. Report the ratio, not compliance. |
| transparency sprig.png | Check actual alpha for intended cutouts and flag opaque, empty or edge-touching art. Inspect edges on light and dark grounds. |
| layout boxes.json | Use measured, axis-aligned bounds for one page. Supply size, safe margin and boxes with ID and [left,top,width,height], in the same units from top left. Exclude backgrounds and intentional overlaps. Inspect flags visually, especially rotated elements. |
| compare proof.png export.png --align | Compare matching page-only images without browser chrome. Explicit alignment downsamples near-identical aspect ratios. Default flag above 0.5 percent of pixels differing by more than 24 intensity levels on any RGB channel. Override with --limit and --delta for the job. Check bounds visually. Antialiasing, compression and scaling can trigger false alarms. Small typos can pass, so check exact copy regardless. |
| links instructions.pdf --expected approved.txt | Inspect PDF link annotations offline against one exact approved destination per line. Keep this file private. Flag editor URLs, insecure actions and missing links. Text-only URLs, redirects, actual permissions and all buyer flows still need manual checks. |
| package buyer-folder manifest.json | Compare a staging directory to an explicit allowlist of relative filenames, maximum count and bytes per file. Flag missing, extra, empty, oversized and conflicting files. Check contents separately. Inspect archives in a safe environment before packaging. |

For chat-only hosts, a geometry example is `{"size":[100,150],"margin":5,"boxes":[{"id":"name","rect":[10,15,80,12]}]}`. A sample manifest is `{"files":["Guide.pdf"],"max_files":1,"max_bytes_each":5000000}`. Use actual current destination limits and expected files. For PDF proof comparisons render each authorized PDF page to the same scale and trim as the approved proof before measuring. Inspect all requested exports again after source changes.

Report the actual measurements and which changes were confirmed visually. Distinguish metric alerts from confirmed defects. Do not change the tolerance merely to suppress a failure.

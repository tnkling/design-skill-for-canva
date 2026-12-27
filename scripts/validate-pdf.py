"""Inspect PDF page sizes and raster placements locally without rendering or editing."""
import math
from pathlib import Path
from measure import parser, count, UNITS_PER_INCH, emit


def inspect_page(pdf, page, number, expected, ppi):
    scale = 72
    width, height = page.get_size()
    x, y, right, top = page.get_trimbox()
    trim = [right - x, top - y]
    if page.get_rotation() in (90, 270):
        trim.reverse()
    results = {"page": number, "page_inches": [round(v / scale, 5) for v in (width, height)],
               "trim_inches": [round(v / scale, 5) for v in trim], "images": []}
    issues = []
    if any(abs(actual - target) > 0.5 for actual, target in zip(trim, expected)):
        issues.append("Trim size or orientation mismatch")
    if any(abs(v - t) > 0.5 for v, t in zip((width, height), trim)):
        issues.append("Check bleed, marks and visible trim manually")
    forms = {}
    for obj in page.get_objects(max_depth=24):
        if obj.type == pdf.raw.FPDF_PAGEOBJ_FORM:
            forms[obj.level] = obj.get_matrix()
            if obj.level == 23:
                issues.append("Nested artwork beyond inspection limit")
            continue
        if obj.type != pdf.raw.FPDF_PAGEOBJ_IMAGE:
            continue
        matrix = obj.get_matrix()
        for level in reversed(range(obj.level)):
            matrix = matrix.multiply(forms[level])
        w, h = obj.get_px_size()
        dx = math.hypot(matrix.a, matrix.b)
        dy = math.hypot(matrix.c, matrix.d)
        index = len(results["images"]) + 1
        row = {"image": index, "pixels": [w, h]}
        results["images"].append(row)
        if min(dx, dy) <= 0:
            issues.append(f"Image {index} has unknown scale")
            continue
        if abs(matrix.a * matrix.c + matrix.b * matrix.d) > 0.001 * dx * dy:
            issues.append(f"Image {index} is skewed, verify placement")
        values = [w * scale / dx, h * scale / dy]
        row["ppi_xy"] = [round(n, 3) for n in values]
        if min(values) + 0.001 < ppi:
            issues.append(f"Image {index} below target PPI")
    return results, [f"Page {number}: {reason}" for reason in issues]


def main():
    p = parser(__doc__)
    p.add_argument("file", type=Path)
    p.add_argument("--pages", type=count, required=True)
    a = p.parse_args()
    if not a.ppi:
        p.error("Supply the target --ppi for this job")
    try:
        import pypdfium2 as pdf
    except ImportError:
        p.error("Optional pypdfium2 unavailable. See README or use manual inspection.")
    expected = [float(n * 72 / UNITS_PER_INCH[a.unit]) for n in a.size]
    report = {"review": [], "pages": [], "target_ppi": float(a.ppi),
              "scope": "Measured page boxes and raster placements only. Inspect visual proof separately."}
    try:
        report["bytes"] = a.file.stat().st_size
        with pdf.PdfDocument(a.file) as doc:
            report["page_count"] = len(doc)
            if len(doc) != a.pages:
                report["review"].append("Unexpected page count")
            for number, page in enumerate(doc, 1):
                try:
                    data, issues = inspect_page(pdf, page, number, expected, float(a.ppi))
                    report["pages"].append(data)
                    report["review"].extend(issues)
                finally:
                    page.close()
    except (OSError, pdf.PdfiumError, ValueError, RuntimeError) as error:
        p.error(f"Inspection incomplete: {error}")
    return emit(report)


if __name__ == "__main__":
    raise SystemExit(main())

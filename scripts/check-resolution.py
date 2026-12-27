"""Plan a printed frame or check an exact pixel canvas."""
from math import ceil
from measure import parser, nonnegative, count, emit, UNITS_PER_INCH


def main():
    p = parser(__doc__, screen=True)
    p.add_argument("--pixels", nargs=2, type=count, metavar=("WIDTH", "HEIGHT"))
    p.add_argument("--bleed", type=nonnegative, default=0, help="Per edge, in the chosen unit")
    p.add_argument("--fit", choices=["cover", "contain"])
    a = p.parse_args()
    result = {"review": []}
    if a.unit == "px":
        if a.ppi or a.bleed or a.fit or any(n.denominator != 1 for n in a.size):
            p.error("Use whole pixels without PPI, physical bleed or fit mode")
        result["target_px"] = list(map(int, a.size))
        if a.pixels:
            result["actual_px"] = a.pixels
            if a.pixels != a.size:
                result["review"].append("Pixel dimensions differ")
        return emit(result)

    if not a.ppi or bool(a.fit) != bool(a.pixels):
        p.error("Print needs --ppi. Supply --pixels and --fit together to check a source.")
    inches = [(v + 2 * a.bleed) / UNITS_PER_INCH[a.unit] for v in a.size]
    result.update(frame_inches=[float(d) for d in inches], target_ppi=float(a.ppi),
                  frame_target_px=[ceil(d * a.ppi) for d in inches])
    if a.pixels:
        axis = [n / d for n, d in zip(a.pixels, inches)]
        density = min(axis) if a.fit == "cover" else max(axis)
        result.update(source_px=a.pixels, fit=a.fit, effective_ppi=round(float(density), 3),
                      placed_inches=[float(n / density) for n in a.pixels],
                      source_target_px=[ceil(n * a.ppi / density) for n in a.pixels])
        if density < a.ppi:
            result["review"].append("Source below target at placement")
        if axis[0] != axis[1]:
            result["geometry"] = "crop" if a.fit == "cover" else "unused frame space"
    return emit(result)


if __name__ == "__main__":
    raise SystemExit(main())

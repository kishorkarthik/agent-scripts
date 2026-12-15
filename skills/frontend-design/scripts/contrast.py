#!/usr/bin/env python3
"""WCAG contrast checker with an OKLCH-based "nearest passing color" fixer.

Usage examples:

  # Check one or more foreground/background pairs (hex, #rgb or #rrggbb)
  python contrast.py "#2b2a28" "#f3eee4"  "#8a8f87" "#f3eee4"

  # Same, but suggest the nearest passing foreground for each failure
  python contrast.py --fix --level body "#8a8f87" "#f3eee4"

  # Check a palette file. JSON shape:
  #   {"colors": {"ground": "#f3eee4", "ink": "#2b2a28", "accent": "#b4492d"},
  #    "pairs":  [["ink", "ground", "body"], ["accent", "ground", "large"]]}
  python contrast.py --palette palette.json

  # Print an all-against-all ratio matrix for a palette file
  python contrast.py --palette palette.json --matrix

Levels: body = 4.5, large = 3.0 (18pt+/14pt bold+), ui = 3.0 (borders, icons,
focus rings), enhanced = 7.0 (WCAG AAA body). Exit status is 1 if any
checked pair fails, so it can gate a build.
"""
import argparse
import json
import math
import sys

LEVELS = {"body": 4.5, "large": 3.0, "ui": 3.0, "enhanced": 7.0}


def parse_hex(s):
    s = s.strip().lstrip("#")
    if len(s) == 3:
        s = "".join(c * 2 for c in s)
    if len(s) != 6:
        raise ValueError(f"Not a hex color: {s!r}")
    return tuple(int(s[i:i + 2], 16) / 255 for i in (0, 2, 4))


def to_hex(rgb):
    return "#" + "".join(f"{round(max(0, min(1, c)) * 255):02x}" for c in rgb)


def lin(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def unlin(c):
    return 12.92 * c if c <= 0.0031308 else 1.055 * (c ** (1 / 2.4)) - 0.055


def luminance(rgb):
    r, g, b = (lin(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(a, b):
    la, lb = luminance(a), luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


# --- OKLab / OKLCH -----------------------------------------------------------

def rgb_to_oklab(rgb):
    r, g, b = (lin(c) for c in rgb)
    l = 0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b
    m = 0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b
    s = 0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b
    l_, m_, s_ = (math.copysign(abs(x) ** (1 / 3), x) for x in (l, m, s))
    return (
        0.2104542553 * l_ + 0.7936177850 * m_ - 0.0040720468 * s_,
        1.9779984951 * l_ - 2.4285922050 * m_ + 0.4505937099 * s_,
        0.0259040371 * l_ + 0.7827717662 * m_ - 0.8086757660 * s_,
    )


def oklab_to_linrgb(L, a, b):
    l_ = L + 0.3963377774 * a + 0.2158037573 * b
    m_ = L - 0.1055613458 * a - 0.0638541728 * b
    s_ = L - 0.0894841775 * a - 1.2914855480 * b
    l, m, s = l_ ** 3, m_ ** 3, s_ ** 3
    return (
        4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
        -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
        -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s,
    )


def rgb_to_oklch(rgb):
    L, a, b = rgb_to_oklab(rgb)
    return L, math.hypot(a, b), math.degrees(math.atan2(b, a)) % 360


def oklch_to_rgb(L, C, H):
    """Convert to sRGB, reducing chroma by bisection until in gamut."""
    def conv(c):
        a, b = C_ * math.cos(math.radians(H)), C_ * math.sin(math.radians(H))
        return oklab_to_linrgb(L, a, b)

    C_ = C
    lo, hi = 0.0, C
    rgb = conv(C_)
    if not all(-1e-6 <= x <= 1 + 1e-6 for x in rgb):
        for _ in range(30):
            mid = (lo + hi) / 2
            C_ = mid
            rgb = conv(C_)
            if all(-1e-6 <= x <= 1 + 1e-6 for x in rgb):
                lo = mid
            else:
                hi = mid
        C_ = lo
        rgb = conv(C_)
    return tuple(unlin(max(0.0, min(1.0, x))) for x in rgb)


def nudge(fg, bg, target):
    """Move fg lightness away from bg until the ratio meets target,
    keeping hue and (as far as gamut allows) chroma."""
    L, C, H = rgb_to_oklch(fg)
    bg_L = rgb_to_oklch(bg)[0]
    step = -0.004 if L < bg_L else 0.004
    # try the natural direction first, then the opposite as a fallback
    for direction in (step, -step):
        cur = L
        for _ in range(250):
            cand = oklch_to_rgb(cur, C, H)
            if ratio(cand, bg) >= target:
                return cand
            cur += direction
            if cur < 0 or cur > 1:
                break
    return None


def check(fg, bg, level, fix):
    need = LEVELS[level]
    r = ratio(fg, bg)
    ok = r >= need
    line = f"{to_hex(fg)} on {to_hex(bg)}  {r:5.2f}:1  {level} (needs {need})  {'PASS' if ok else 'FAIL'}"
    if not ok and fix:
        alt = nudge(fg, bg, need)
        if alt:
            line += f"  -> try {to_hex(alt)} ({ratio(alt, bg):.2f}:1)"
        else:
            line += "  -> no passing lightness found; change the background"
    return ok, line


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("colors", nargs="*", help="alternating foreground background hex values")
    ap.add_argument("--palette", help="JSON palette file")
    ap.add_argument("--level", default="body", choices=LEVELS, help="default level for positional pairs")
    ap.add_argument("--fix", action="store_true", help="suggest nearest passing foreground for failures")
    ap.add_argument("--matrix", action="store_true", help="print all-pairs ratio matrix for --palette")
    args = ap.parse_args()

    results = []
    if args.palette:
        with open(args.palette) as f:
            data = json.load(f)
        colors = {k: parse_hex(v) for k, v in data["colors"].items()}
        if args.matrix:
            names = list(colors)
            w = max(len(n) for n in names) + 2
            print(" " * w + "".join(f"{n:>{w}}" for n in names))
            for a in names:
                print(f"{a:<{w}}" + "".join(f"{ratio(colors[a], colors[b]):>{w}.2f}" for b in names))
        for pair in data.get("pairs", []):
            fg, bg = pair[0], pair[1]
            level = pair[2] if len(pair) > 2 else "body"
            ok, line = check(colors[fg], colors[bg], level, args.fix)
            results.append(ok)
            print(f"{fg:>10} / {bg:<10} {line}")
    if args.colors:
        if len(args.colors) % 2:
            sys.exit("Positional colors must come in foreground/background pairs.")
        for i in range(0, len(args.colors), 2):
            ok, line = check(parse_hex(args.colors[i]), parse_hex(args.colors[i + 1]), args.level, args.fix)
            results.append(ok)
            print(line)
    if not results and not args.matrix:
        ap.print_help()
        return 0
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())

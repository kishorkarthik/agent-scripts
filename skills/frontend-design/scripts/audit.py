#!/usr/bin/env python3
"""Static audit for generic-looking ("templated") front-end output and common
accessibility gaps. It is a heuristic: every finding is a question to answer,
not a verdict. See references/defaults-and-tells.md.

Usage:
  python audit.py path [path ...]        # files or directories
  python audit.py site/ --strict         # exit 1 if any ERROR finding
  python audit.py index.html --json      # machine-readable output

Scans .html .htm .css .scss .jsx .tsx .js .ts .vue .svelte .astro files.
Severity: ERROR = accessibility or robustness gap, WARN = probable default
or tell, INFO = worth a look.
"""
import argparse
import colorsys
import json
import os
import re
import sys
from collections import defaultdict

EXTS = {".html", ".htm", ".css", ".scss", ".jsx", ".tsx", ".js", ".ts", ".vue", ".svelte", ".astro"}
SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", ".nuxt", ".svelte-kit", "vendor"}
MARKUP_EXTS = {".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte", ".astro"}

REFLEX_FONTS = {
    "inter", "roboto", "open sans", "poppins", "montserrat", "playfair display",
    "fraunces", "instrument serif", "space grotesk", "manrope", "outfit", "dm sans",
    "plus jakarta sans", "lato", "nunito sans",
}
TINTED_BLACKS = {"#0b0b0b", "#0a0a0a", "#0d0d0d", "#111", "#111111", "#121212"}
GENERATED_WORDS = [
    "elevate", "unlock", "empower", "supercharge", "streamline", "leverage", "harness",
    "reimagine", "revolutionize", "seamless", "effortless", "game-changing", "cutting-edge",
    "best-in-class", "world-class", "next-generation", "holistic",
]
GENERATED_PHRASES = ["welcome to", "in today's", "whether you're a", "built for", "everything you need to"]
PLACEHOLDERS = [r"lorem ipsum", r"feature (one|two|three|1|2|3)\b", r"your tagline", r"john doe", r"jane doe",
                r"company name", r"your (company|brand|product) (name|here)", r"placeholder text"]

findings = defaultdict(list)  # key -> list of (severity, message, [(file, line)])
meta = {}


def add(key, severity, message, locs):
    if locs:
        findings[key] = (severity, message, locs)


def line_of(text, idx):
    return text.count("\n", 0, idx) + 1


def hex_to_rgb(h):
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def dist(a, b):
    return sum((x - y) ** 2 for x, y in zip(a, b)) ** 0.5


def gather(paths):
    files = []
    for p in paths:
        if os.path.isdir(p):
            for root, dirs, names in os.walk(p):
                dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
                for n in names:
                    if os.path.splitext(n)[1].lower() in EXTS:
                        files.append(os.path.join(root, n))
        elif os.path.isfile(p):
            files.append(p)
    return sorted(files)


def scan(files):
    all_text = {}
    for f in files:
        try:
            with open(f, encoding="utf-8", errors="replace") as fh:
                all_text[f] = fh.read()
        except OSError:
            pass
    return all_text


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--strict", action="store_true", help="exit 1 if any ERROR finding")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    files = gather(args.paths)
    if not files:
        sys.exit("No scannable files found.")
    texts = scan(files)
    union = "\n".join(texts.values())

    # ---------------- Fonts ----------------
    locs = []
    for f, t in texts.items():
        for m in re.finditer(r"font-family\s*:\s*([^;}{]+)", t, re.I):
            first = m.group(1).split(",")[0].strip().strip("'\"").lower()
            if first in REFLEX_FONTS:
                locs.append((f, line_of(t, m.start()), first))
        for m in re.finditer(r"fonts\.googleapis\.com/css2?\?([^\"')\s]+)", t):
            for fam in re.findall(r"family=([^:&;]+)", m.group(1)):
                name = fam.replace("+", " ").lower()
                if name in REFLEX_FONTS:
                    locs.append((f, line_of(t, m.start()), name))
    names = sorted({x[2] for x in locs})
    add("fonts", "WARN",
        f"Reflex typeface(s) in use: {', '.join(names)}. Fine if the brief names them or you can say why they are best here; otherwise choose by intent (references/typography.md).",
        [(f, l) for f, l, _ in locs])

    # ---------------- Colors ----------------
    hexes = []
    for f, t in texts.items():
        for m in re.finditer(r"#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b", t):
            hexes.append((f, line_of(t, m.start()), m.group(0).lower()))
    cream = [(f, l) for f, l, h in hexes if dist(hex_to_rgb(h), (0xF4, 0xF1, 0xEA)) <= 14]
    clay = [(f, l) for f, l, h in hexes if dist(hex_to_rgb(h), (0xD9, 0x77, 0x57)) <= 28]
    if cream and clay:
        add("attractor_warm", "WARN",
            "Warm editorial attractor: a near-cream ground and a terracotta/clay accent both appear. Legitimate for some subjects (a bookshop, a tea label); a tell for most others.",
            cream[:3] + clay[:3])
    tinted = [(f, l) for f, l, h in hexes if h in TINTED_BLACKS]
    add("tinted_black", "INFO",
        "Stock tinted near-black (#0b0b0b / #111 family). Pick the real black of this subject's world, or tint it by a visible, deliberate amount.", tinted)
    neon, darks = [], []
    for f, l, h in hexes:
        r, g, b = (c / 255 for c in hex_to_rgb(h))
        hh, s, v = colorsys.rgb_to_hsv(r, g, b)
        if 0.18 <= hh <= 0.40 and s > 0.75 and v > 0.85:
            neon.append((f, l))
        if v < 0.12:
            darks.append((f, l))
    if neon and darks:
        add("attractor_neon", "WARN",
            "Dark-with-one-neon attractor: a near-black and an acid-green accent both appear. Check whether the subject has anything to do with night, code, or edge.",
            neon[:3] + darks[:2])

    # ---------------- Eyebrow / tracked caps ----------------
    eyebrow = []
    for f, t in texts.items():
        for m in re.finditer(r"([^{}]+)\{([^{}]*)\}", t):
            body = m.group(2)
            if re.search(r"text-transform\s*:\s*uppercase", body, re.I):
                ls = re.search(r"letter-spacing\s*:\s*([\d.]+)(em|px|rem)", body, re.I)
                if ls:
                    val, unit = float(ls.group(1)), ls.group(2)
                    em = val if unit == "em" else (val / 16 if unit == "px" else val)
                    if em >= 0.06:
                        eyebrow.append((f, line_of(t, m.start())))
        for m in re.finditer(r"""class(?:Name)?\s*=\s*["'`{]([^"'`}]*)""", t):
            toks = m.group(1).split()
            if "uppercase" in toks and any(x in toks for x in ("tracking-wide", "tracking-wider", "tracking-widest")):
                eyebrow.append((f, line_of(t, m.start())))
    if len(eyebrow) >= 2:
        add("eyebrow", "WARN",
            f"{len(eyebrow)} tracked all-caps text rules (the eyebrow/label pattern). Keep only where the content truly is a label, code, or stamp.",
            eyebrow)

    # ---------------- Radii and shadows ----------------
    radii = defaultdict(list)
    for f, t in texts.items():
        for m in re.finditer(r"border-radius\s*:\s*([^;}{]+)", t, re.I):
            v = re.sub(r"\s+", " ", m.group(1).strip().lower())
            if v not in ("0", "0px", "inherit", "50%", "9999px", "999px", "100%", "initial", "unset"):
                radii[v].append((f, line_of(t, m.start())))
        for m in re.finditer(r"\brounded(?:-[a-z]+)?(?:-(?:sm|md|lg|xl|2xl|3xl))?\b", t):
            if "class" in t[max(0, m.start() - 200):m.start()]:
                radii["tw:" + m.group(0)].append((f, line_of(t, m.start())))
    if radii:
        total = sum(len(v) for v in radii.values())
        distinct = len(radii)
        if distinct >= 5:
            add("radii_many", "WARN",
                f"{distinct} distinct border radii in use. Choose at most two with assigned roles.",
                [l for v in radii.values() for l in v][:6])
        elif distinct == 1 and total >= 6:
            only = next(iter(radii))
            add("radii_one", "WARN",
                f"One radius ({only}) applied {total} times regardless of hierarchy. Give controls and containers different shapes, or commit to square corners on purpose.",
                next(iter(radii.values()))[:6])

    shadows = defaultdict(list)
    for f, t in texts.items():
        for m in re.finditer(r"box-shadow\s*:\s*([^;}{]+)", t, re.I):
            v = re.sub(r"\s+", "", m.group(1).lower())
            if v not in ("none", "inherit", "initial", "unset"):
                shadows[v].append((f, line_of(t, m.start())))
    if shadows:
        total = sum(len(v) for v in shadows.values())
        if len(shadows) == 1 and total >= 4:
            add("shadow_same", "WARN",
                f"The same box-shadow appears {total} times. Pick one depth strategy and give shadows a role (usually only things that float).",
                next(iter(shadows.values()))[:6])
    soft = []
    for f, t in texts.items():
        for m in re.finditer(r"rgba?\(\s*0\s*,\s*0\s*,\s*0\s*,\s*0?\.(?:0[5-9]|1|12|15)\s*\)", t):
            ctx = t[max(0, m.start() - 80):m.start()]
            if "shadow" in ctx:
                soft.append((f, line_of(t, m.start())))
    if len(soft) >= 3:
        add("shadow_grey", "INFO", "Soft grey rgba(0,0,0,.1) shadows repeated. Tint shadows toward the ground hue and keep a consistent light direction.", soft[:6])

    # ---------------- Gradients ----------------
    grad = []
    for f, t in texts.items():
        for m in re.finditer(r"(?:linear|radial|conic)-gradient\(|bg-gradient-to|\bbg-clip-text\b|background-clip\s*:\s*text", t):
            grad.append((f, line_of(t, m.start())))
    if len(grad) >= 3:
        add("gradients", "WARN",
            f"{len(grad)} gradient uses (including gradient text/clip). Ask what each one represents; ambient gradient washes and gradient headlines are common tells.",
            grad[:8])

    # ---------------- Motion ----------------
    trans_all = []
    for f, t in texts.items():
        for m in re.finditer(r"transition\s*:\s*all\b|\btransition-all\b", t):
            trans_all.append((f, line_of(t, m.start())))
    add("transition_all", "WARN", "`transition: all` animates unintended properties and can cause jank. List the properties explicitly.", trans_all)

    entrance = []
    for f, t in texts.items():
        for m in re.finditer(r"@keyframes\s+([\w-]+)\s*\{(.*?)\}\s*\}", t, re.S):
            body = m.group(2)
            if "opacity" in body and re.search(r"translate|transform", body):
                entrance.append((f, line_of(t, m.start())))
        for m in re.finditer(r"data-aos|whileInView|\banimate-(?:in|fade)|\bfade-?up\b|\bslide-?up\b", t, re.I):
            entrance.append((f, line_of(t, m.start())))
    if len(entrance) >= 2:
        add("entrance", "WARN",
            "Fade/slide entrance animation machinery found. A fade-up on every section is the generic default; allow one orchestrated moment instead.",
            entrance[:8])

    hoverlift = []
    for f, t in texts.items():
        for m in re.finditer(r"([^{}]*:hover[^{}]*)\{([^{}]*)\}", t):
            if re.search(r"translateY\(\s*-", m.group(2)) and "shadow" in m.group(2):
                hoverlift.append((f, line_of(t, m.start())))
        for m in re.finditer(r"hover:-translate-y[\w-]*", t):
            hoverlift.append((f, line_of(t, m.start())))
    if len(hoverlift) >= 2:
        add("hoverlift", "INFO", "Repeated hover lift (translateY plus larger shadow). Design a state that fits each interactive element.", hoverlift[:6])

    has_motion = re.search(r"@keyframes|animation\s*:|transition\s*:|animation-name|\banimate-|framer-motion", union)
    if has_motion and not re.search(r"prefers-reduced-motion|motion-reduce|useReducedMotion", union):
        add("reduced_motion", "ERROR",
            "Animation or transitions present but no prefers-reduced-motion handling found.",
            [(files[0], 1)])

    # ---------------- Focus ----------------
    outline_off = []
    for f, t in texts.items():
        for m in re.finditer(r"outline\s*:\s*(?:none|0)\b|outline-none\b", t):
            outline_off.append((f, line_of(t, m.start())))
    if outline_off and not re.search(r":focus-visible|focus-visible:", union):
        add("focus", "ERROR",
            "Outlines are removed but no :focus-visible styling exists. Keyboard users cannot see where they are.",
            outline_off[:6])
    elif outline_off:
        add("focus_check", "INFO", "Outlines removed somewhere; confirm each has a visible :focus-visible replacement.", outline_off[:6])
    if not outline_off and not re.search(r":focus-visible|focus-visible:|:focus\b", union) and any(os.path.splitext(f)[1] in {".css", ".scss"} for f in files):
        add("focus_missing", "INFO", "No custom focus styling found. Browser defaults work, but a designed ring that matches the palette is part of the quality floor.", [(files[0], 1)])

    # ---------------- Markup checks ----------------
    for f, t in texts.items():
        ext = os.path.splitext(f)[1].lower()
        if ext in (".html", ".htm"):
            if "<html" in t.lower():
                if not re.search(r"<html[^>]*\blang\s*=", t, re.I):
                    add(f"lang:{f}", "ERROR", "<html> has no lang attribute.", [(f, 1)])
                if not re.search(r"<meta[^>]+name=[\"']viewport[\"']", t, re.I):
                    add(f"viewport:{f}", "ERROR", "Missing viewport meta tag; the page will not be responsive on phones.", [(f, 1)])
                if not re.search(r"<title>\s*\S", t, re.I):
                    add(f"title:{f}", "WARN", "Missing or empty <title>.", [(f, 1)])
                h1s = re.findall(r"<h1\b", t, re.I)
                if len(h1s) != 1:
                    add(f"h1:{f}", "WARN", f"Expected exactly one <h1>, found {len(h1s)}.", [(f, 1)])
                levels = [int(x) for x in re.findall(r"<h([1-6])\b", t, re.I)]
                jumps = [i for i in range(1, len(levels)) if levels[i] - levels[i - 1] > 1]
                if jumps:
                    add(f"hjump:{f}", "WARN", "Heading levels skip (for example h2 straight to h4).", [(f, 1)])
                if not re.search(r"<main\b", t, re.I):
                    add(f"main:{f}", "INFO", "No <main> landmark.", [(f, 1)])
        if ext in MARKUP_EXTS:
            noalt = []
            for m in re.finditer(r"<img\b[^>]*>", t, re.I | re.S):
                if not re.search(r"\balt\s*=", m.group(0), re.I) and "{...props}" not in m.group(0):
                    noalt.append((f, line_of(t, m.start())))
            add(f"alt:{f}", "ERROR", "<img> without an alt attribute (use alt=\"\" for decorative images).", noalt)
            for m in re.finditer(r"<a\b[^>]*href=[\"']#[\"'][^>]*>", t, re.I):
                add(f"deadlink:{f}", "INFO", 'Placeholder links with href="#".', [(f, line_of(t, m.start()))])
                break

    # ---------------- Copy and chrome (markup files only) ----------------
    placeholders, generated, dots, arrows, dashes, numbered = [], [], [], [], [], []
    for f, t in texts.items():
        if os.path.splitext(f)[1].lower() not in MARKUP_EXTS:
            continue
        body = re.sub(r"<(script|style)\b.*?</\1>", lambda m: "\n" * m.group(0).count("\n"), t, flags=re.S | re.I)
        for pat in PLACEHOLDERS:
            for m in re.finditer(pat, body, re.I):
                placeholders.append((f, line_of(body, m.start())))
        for w in GENERATED_WORDS:
            for m in re.finditer(r"(?<![\w-])" + re.escape(w) + r"(?![\w-])", body, re.I):
                generated.append((f, line_of(body, m.start())))
        for w in GENERATED_PHRASES:
            for m in re.finditer(re.escape(w), body, re.I):
                generated.append((f, line_of(body, m.start())))
        for m in re.finditer(r">([^<>]{3,60})<", body):
            txt = m.group(1)
            if re.search(r"\S\s·\s\S", txt):
                dots.append((f, line_of(body, m.start())))
            if re.search(r"\w\s—\s\w", txt) and len(txt) <= 40:
                dashes.append((f, line_of(body, m.start())))
            if re.search(r"→\s*$", txt.strip()):
                arrows.append((f, line_of(body, m.start())))
            if re.fullmatch(r"\s*0[1-9]\s*(/.*)?", txt):
                numbered.append((f, line_of(body, m.start())))
    add("placeholders", "WARN", "Placeholder copy remains (lorem ipsum, 'Feature one', 'John Doe'). Invent concrete content from the subject vocabulary.", placeholders[:8])
    if len(generated) >= 3:
        add("generated_copy", "WARN", f"{len(generated)} phrases common in generated copy (elevate, unlock, seamless, 'Welcome to'...). Say the specific thing instead (references/copywriting.md).", generated[:8])
    if len(dots) >= 3:
        add("middots", "INFO", "Meta strings joined with middle dots (A · B · C) repeated; a common template-chrome tell.", dots[:6])
    if len(arrows) >= 3:
        add("arrows", "INFO", "Arrow glyph appended to many links/buttons; a common template-chrome tell.", arrows[:6])
    if len(dashes) >= 2:
        add("dashlabels", "INFO", "Labels built as 'WORD — fragment' with a spaced em dash.", dashes[:6])
    if len(numbered) >= 3:
        add("numbered", "INFO", "Numbered markers (01, 02, 03). Only appropriate if the content is a real sequence.", numbered[:6])

    # ---------------- Misc ----------------
    tiny = []
    for f, t in texts.items():
        for m in re.finditer(r"font-size\s*:\s*([\d.]+)(px|rem|em)", t):
            v, u = float(m.group(1)), m.group(2)
            px = v if u == "px" else v * 16
            if px < 12:
                tiny.append((f, line_of(t, m.start())))
    add("tiny_text", "INFO", "Text set below 12px. Reserve for non-essential fine print.", tiny[:6])

    imp = [(f, line_of(t, m.start())) for f, t in texts.items() for m in re.finditer(r"!important", t)]
    if len(imp) > 10:
        add("important", "WARN", f"{len(imp)} uses of !important; usually a sign of specificity fights. Use cascade layers and flat selectors.", imp[:4])

    tw = []
    for f, t in texts.items():
        for m in re.finditer(r"\b(?:bg|text|border|from|to|via|ring)-(?:slate|gray|zinc|neutral|stone|indigo|violet|purple)-\d{2,3}\b", t):
            tw.append((f, line_of(t, m.start())))
    if len(tw) >= 8:
        add("tw_palette", "WARN", f"{len(tw)} uses of stock Tailwind palette classes (slate/zinc/indigo/violet). Map the plan's tokens into the theme instead.", tw[:6])

    # ---------------- Report ----------------
    order = {"ERROR": 0, "WARN": 1, "INFO": 2}
    items = sorted(findings.items(), key=lambda kv: (order[kv[1][0]], kv[0]))
    counts = defaultdict(int)
    for _, (sev, _, _) in items:
        counts[sev] += 1

    if args.json:
        out = [{"key": k, "severity": s, "message": m,
                "locations": [{"file": f, "line": l} for f, l in locs[:10]]} for k, (s, m, locs) in items]
        print(json.dumps({"files": len(files), "findings": out}, indent=2))
    else:
        print(f"Scanned {len(files)} file(s).\n")
        if not items:
            print("No findings. (That does not prove the design is distinctive; run the swap test.)")
        for _, (sev, msg, locs) in items:
            print(f"[{sev}] {msg}")
            seen = []
            for f, l in locs:
                tag = f"{f}:{l}"
                if tag not in seen:
                    seen.append(tag)
            print("    " + ", ".join(seen[:5]) + (f" (+{len(seen) - 5} more)" if len(seen) > 5 else ""))
        print(f"\nSummary: {counts['ERROR']} error(s), {counts['WARN']} warning(s), {counts['INFO']} note(s).")
        print("Treat each finding as a question: is this here because the subject calls for it, or because it was easy?")

    return 1 if (args.strict and counts["ERROR"]) else 0


if __name__ == "__main__":
    sys.exit(main())

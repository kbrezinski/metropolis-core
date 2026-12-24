"""Write the Metropolis logo for one or more sub-names, in light and dark versions.

    uv run python docs/logo/make_logo.py core
    uv run python docs/logo/make_logo.py scan --output ../metropolis-scan/docs/logo

Lettering is drawn as shapes because GitHub does not load fonts in README images.
"""

import argparse
import math
from pathlib import Path

THEMES = {"light": ("#16243B", "#B97A1A"), "dark": ("#EDF1F7", "#E9B44C")}


def glyph(c, s):
    """Return the width and stroke path of a capital letter in a 100-unit cell."""
    t, T, B = s / 2, s / 2, 100 - s / 2
    r4 = (B - T) / 4

    def polar(cx, cy, r, a):
        a = math.radians(a)
        return f"{cx + r * math.cos(a):.2f},{cy + r * math.sin(a):.2f}"

    def v(x):
        return f"M{x},0V100"

    R = 50 - t
    if c == "M":
        w = 96
        return w, v(t) + v(w - t) + f"M{t - 12},-20L{w / 2},{82 - t}L{w - t + 12},-20"
    if c == "E":
        w = 54
        return w, v(t) + f"M0,{T}H{w}M0,50H{w - 7}M0,{B}H{w}"
    if c == "F":
        w = 52
        return w, v(t) + f"M0,{T}H{w}M0,50H{w - 7}"
    if c == "T":
        w = 66
        return w, v(w / 2) + f"M0,{T}H{w}"
    if c == "L":
        w = 52
        return w, v(t) + f"M0,{B}H{w}"
    if c == "I":
        w = s
        return w, v(t)
    if c == "H":
        w = 76
        return w, v(t) + v(w - t) + f"M0,50H{w}"
    if c == "O":
        w = 100
        return w, f"M50,{T}A{R},{R} 0 1 1 49.99,{T}Z"
    if c == "Q":
        w = 100
        return w, f"M50,{T}A{R},{R} 0 1 1 49.99,{T}ZM60,62L100,106"
    if c == "C":
        w = 88
        return w, f"M{polar(50, 50, R, -42)}A{R},{R} 0 1 0 {polar(50, 50, R, 42)}"
    if c == "G":
        w = 94
        return w, f"M{polar(50, 50, R, -42)}A{R},{R} 0 1 0 {50 + R},54H56"
    if c == "D":
        w = 84
        return w, v(t) + f"M0,{T}H{w - 50}A{R},{R} 0 0 1 {w - 50},{B}H0"
    if c in "PR":
        rb = 27
        h = 30
        w = h + rb + t
        y = T + 2 * rb
        return w, v(t) + f"M0,{T}H{h}A{rb},{rb} 0 0 1 {h},{y}H0" + (
            f"M{h - 6},{y - 4}L{w - t + 3},112" if c == "R" else ""
        )
    if c == "B":
        h = 32
        w = h + r4 + t
        return w, v(
            t
        ) + f"M0,{T}H{h}A{r4},{r4} 0 0 1 {h},50H0M{h},50A{r4},{r4} 0 0 1 {h},{B}H0"
    if c == "S":
        w = 2 * r4 + s
        x = w / 2
        return (
            w,
            f"M{polar(x, T + r4, r4, -22)}A{r4},{r4} 0 1 0 {x},50A{r4},{r4} 0 1 1 {polar(x, B - r4, r4, 158)}",
        )
    if c == "A":
        w = 88
        return w, f"M{t - 6},112L{w / 2},{t}L{w - t + 6},112M16,72H{w - 16}"
    if c == "N":
        w = 80
        return w, v(t) + v(w - t) + f"M{t - 8},-12L{w - t + 8},112"
    if c == "V":
        w = 86
        return w, f"M{t - 6},-12L{w / 2},{100 - t}L{w - t + 6},-12"
    if c == "W":
        w = 124
        return (
            w,
            f"M{t - 4},-12L{w * 0.29},{100 - t}L{w / 2},10L{w * 0.71},{100 - t}L{w - t + 4},-12",
        )
    if c == "U":
        w = 74
        r = w / 2 - t
        return w, f"M{t},0V{B - r}A{r},{r} 0 0 0 {w - t},{B - r}V0"
    if c == "J":
        w = 52
        r = w / 2 - t
        return w, f"M{w - t},0V{B - r}A{r},{r} 0 0 1 {t},{B - r}"
    if c == "K":
        w = 72
        return w, v(t) + f"M{t},58L{w - 2},-8M{t + 18},42L{w - 2},108"
    if c == "X":
        w = 78
        return w, f"M0,-8L{w},108M{w},-8L0,108"
    if c == "Y":
        w = 80
        return w, f"M0,-10L{w / 2},52L{w},-10M{w / 2},50V100"
    if c == "Z":
        w = 68
        return w, f"M0,{T}H{w}M{w - t - 2},4L{t + 2},96M0,{B}H{w}"
    raise ValueError(f"No letterform for {c!r}; use the letters A-Z")


def text(word, x, stroke, color):
    """Draw a word from x and return its SVG and right edge."""
    scale, gap, parts = 0.76, 20, []
    for letter in word.upper():
        width, path = glyph(letter, stroke)
        # The nested viewport trims diagonals flush with the cap and base lines.
        parts.append(
            f'<svg x="{x:.2f}" y="62" width="{width * scale:.2f}" height="76" '
            f'viewBox="0 0 {width:.2f} 100"><path d="{path}" fill="none" '
            f'stroke="{color}" stroke-width="{stroke}" stroke-miterlimit="10"/></svg>'
        )
        x += (width + gap) * scale
    return "".join(parts), x - gap * scale


def mark(ink, gold):
    """Draw five buildings joined by network nodes that trace an M."""
    nodes = [(22, 34), (61, 78), (100, 122), (139, 78), (178, 34)]
    towers = "".join(
        f'<rect x="{x - 9}" y="{y + 20}" width="18" height="{172 - y}" fill="{ink}"/>'
        for x, y in nodes
    )
    points = " ".join(f"{x},{y}" for x, y in nodes)
    line = f'<polyline points="{points}" fill="none" stroke="{gold}" stroke-width="7"/>'
    dots = "".join(
        f'<circle cx="{x}" cy="{y}" r="12" fill="{gold}"/>' for x, y in nodes
    )
    return towers + line + dots


def logo(name, theme):
    ink, gold = THEMES[theme]
    title = f"Metropolis {name.title()}"
    main, edge = text("metropolis", 236, 19, ink)
    sub, right = text(name, edge + 68, 9, gold)
    rule = f'<rect x="{edge + 32:.1f}" y="50" width="4" height="100" fill="{gold}"/>'
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {right + 10:.0f} 200" '
        f'role="img" aria-label="{title}"><title>{title}</title>'
        f"{mark(ink, gold)}{main}{rule}{sub}</svg>\n"
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("names", nargs="+", help="sub-names, such as core or scan")
    parser.add_argument("--output", type=Path, default=Path(__file__).parent)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    for name in args.names:
        for theme in THEMES:
            path = args.output / f"metropolis-{name.lower()}-{theme}.svg"
            path.write_text(logo(name, theme), encoding="utf-8", newline="\n")
            print(path)


if __name__ == "__main__":
    main()

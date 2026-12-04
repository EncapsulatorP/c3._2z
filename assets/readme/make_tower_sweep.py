"""Draw assets/readme/tower-sweep.svg from the committed Test 1 base sweep.

Input : outputs/omega_stability/test2_residue_vs_c.csv  (columns c, omega;
        written by omega_stability_tests.py, z = 1, eps = 1e-6, 500 points)
Output: assets/readme/tower-sweep.svg

Standard library only.  Run from the repository root:

    python assets/readme/make_tower_sweep.py

Every number printed in the figure is read from the CSV; nothing is typed in.
"""
from __future__ import annotations

import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "outputs" / "omega_stability" / "test2_residue_vs_c.csv"
TARGET = ROOT / "assets" / "readme" / "tower-sweep.svg"

W, H = 1200, 520
LEFT, RIGHT, TOP, BOTTOM = 110, 60, 96, 84
NAVY, PANEL, GRID, INK, DIM = "#0b132b", "#111a3a", "#2a3566", "#eef1ff", "#aab3dd"
BLUE, VIOLET, ORANGE, YELLOW, PINK = "#5aa9ff", "#a78bfa", "#ffa64d", "#ffd166", "#ff7ac6"


def load() -> list[tuple[float, float]]:
    with SOURCE.open(newline="") as handle:
        rows = [(float(r["c"]), abs(float(r["omega"]))) for r in csv.DictReader(handle)]
    return [(c, w) for c, w in rows if w > 0.0]


def sci(value: float) -> str:
    exponent = math.floor(math.log10(value))
    mantissa = value / 10 ** exponent
    return f"{mantissa:.2f} × 10^{exponent}" if exponent < -3 else f"{value:.3f}"


def main() -> None:
    rows = load()
    c_min, c_max = rows[0][0], rows[-1][0]
    logs = [math.log10(w) for _, w in rows]
    y_top, y_bottom = 0.0, 10 * math.floor(min(logs) / 10)

    def x(c: float) -> float:
        return LEFT + (c - c_min) / (c_max - c_min) * (W - LEFT - RIGHT)

    def y(log_value: float) -> float:
        return TOP + (y_top - log_value) / (y_top - y_bottom) * (H - TOP - BOTTOM)

    path = " ".join(f"{'M' if i == 0 else 'L'}{x(c):.1f},{y(l):.1f}" for i, ((c, _), l) in enumerate(zip(rows, logs)))
    area = path + f" L{x(c_max):.1f},{y(y_top):.1f} L{x(c_min):.1f},{y(y_top):.1f} Z"

    def nearest(target: float) -> tuple[float, float]:
        return min(rows, key=lambda row: abs(row[0] - target))

    marks = [(rows[0], ORANGE, "start"), (nearest(1.5), YELLOW, "middle"), (nearest(2.0), PINK, "middle"), (rows[-1], ORANGE, "end")]

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">',
        '<title id="t">Test 1 base sweep: the perturbation that reaches the seed of a depth-three tower</title>',
        f'<desc id="d">Absolute residue |omega| against the base c from {c_min:.2f} to {c_max:.2f} at z = 1, on a base-10 logarithmic axis. '
        f'It falls from {sci(rows[0][1])} at c = {c_min:.2f} to {sci(rows[-1][1])} at c = {c_max:.2f}.</desc>',
        '<defs>',
        f'<linearGradient id="line" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="{BLUE}"/><stop offset="1" stop-color="{VIOLET}"/></linearGradient>',
        f'<linearGradient id="fill" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{VIOLET}" stop-opacity="0.05"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0.28"/></linearGradient>',
        '</defs>',
        f'<rect width="{W}" height="{H}" rx="18" fill="{NAVY}"/>',
        f'<rect x="{LEFT}" y="{TOP}" width="{W - LEFT - RIGHT}" height="{H - TOP - BOTTOM}" fill="{PANEL}"/>',
        f'<text x="{LEFT}" y="44" fill="{INK}" font-family="Georgia, serif" font-size="28">How much of a nudge at the top reaches the seed?</text>',
        f'<text x="{LEFT}" y="72" fill="{DIM}" font-family="ui-monospace, Menlo, monospace" font-size="15">'
        f'Test 1 · tower c^(c^(c^u)), u = 2z, z = 1, ε = 10^-6 · {len(rows)} bases from the committed sweep</text>',
    ]
    step = 20
    tick = y_top
    while tick >= y_bottom:
        out.append(f'<line x1="{LEFT}" x2="{W - RIGHT}" y1="{y(tick):.1f}" y2="{y(tick):.1f}" stroke="{GRID}" stroke-width="1"/>')
        label = "1" if tick == 0 else f"10^{int(tick)}"
        out.append(f'<text x="{LEFT - 12}" y="{y(tick) + 5:.1f}" fill="{DIM}" font-family="ui-monospace, Menlo, monospace" font-size="14" text-anchor="end">{label}</text>')
        tick -= step
    for c_tick in (1.0 + 0.25 * k for k in range(1, 7)):
        if c_min <= c_tick <= c_max:
            out.append(f'<line x1="{x(c_tick):.1f}" x2="{x(c_tick):.1f}" y1="{TOP}" y2="{H - BOTTOM}" stroke="{GRID}" stroke-width="1"/>')
            out.append(f'<text x="{x(c_tick):.1f}" y="{H - BOTTOM + 24}" fill="{DIM}" font-family="ui-monospace, Menlo, monospace" font-size="14" text-anchor="middle">{c_tick:.2f}</text>')
    out += [
        f'<text x="{(LEFT + W - RIGHT) / 2:.0f}" y="{H - 22}" fill="{DIM}" font-family="ui-monospace, Menlo, monospace" font-size="15" text-anchor="middle">base c</text>',
        f'<text transform="translate(30 {(TOP + H - BOTTOM) / 2:.0f}) rotate(-90)" fill="{DIM}" font-family="ui-monospace, Menlo, monospace" font-size="15" text-anchor="middle">|ω| at the seed</text>',
        f'<path d="{area}" fill="url(#fill)"/>',
        f'<path d="{path}" fill="none" stroke="url(#line)" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/>',
    ]
    for (c, w), colour, where in marks:
        px, py = x(c), y(math.log10(w))
        anchor = {"start": "start", "middle": "start", "end": "end"}[where]
        dx = {"start": 14, "middle": 14, "end": -14}[where]
        dy = {"start": 30, "middle": -12, "end": -14}[where]
        out.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="7" fill="{colour}" stroke="{NAVY}" stroke-width="2"/>')
        out.append(f'<text x="{px + dx:.1f}" y="{py + dy:.1f}" fill="{colour}" font-family="ui-monospace, Menlo, monospace" font-size="15" text-anchor="{anchor}">c = {c:.3f} · |ω| = {sci(w)}</text>')
    out.append('</svg>')
    TARGET.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"wrote {TARGET.relative_to(ROOT)} from {SOURCE.relative_to(ROOT)} ({len(rows)} rows)")
    for (c, w), _, _ in marks:
        print(f"  c = {c:.6f}  |omega| = {w:.6e}")


if __name__ == "__main__":
    main()

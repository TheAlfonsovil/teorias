"""Enumerate the toy charge switches and regenerate Figure 1."""

from fractions import Fraction as F
from itertools import combinations
from pathlib import Path

PRE = tuple(map(F, ("0", "-1", "-1.25", "-1.35")))
POST = tuple(map(F, ("0", "-1.50", "-2.20", "-2.40")))
LEFT, RIGHT = F(-7, 4), F(0)


def envelope(energies, mu):
    values = [energy - mu * n for n, energy in enumerate(energies)]
    low = min(values)
    return low, tuple(n for n, value in enumerate(values) if value == low)


def switches(energies):
    crossings = {(energies[j] - energies[i]) / (j - i)
                 for i, j in combinations(range(len(energies)), 2)}
    return {mu for mu in crossings if mu < 0 and len(envelope(energies, mu)[1]) > 1}


def figure(knots):
    def x(mu):
        return 85 + float((mu - LEFT) / (RIGHT - LEFT)) * 550

    def top(energy):
        return 52 - 60 * float(energy)

    def bottom(gain):
        return 348 - 85 * float(gain)

    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 665 410" role="img">',
           '<title>Grand-potential envelopes and their insertion gain</title>',
           '<rect width="665" height="410" fill="white"/>']

    def text(tx, ty, label, anchor="start"):
        svg.append(f'<text x="{tx}" y="{ty}" text-anchor="{anchor}" fill="#222" '
                   f'font-family="sans-serif" font-size="14">{label}</text>')

    for mu in knots[1:-1]:
        svg.append(f'<path d="M{x(mu):.2f} 52 V199 M{x(mu):.2f} 252 V348" '
                   'stroke="#b2b2b2" stroke-dasharray="3 4"/>')
    svg.append('<path d="M85 52 V199 H635 M85 252 V348 H635" fill="none" stroke="#222"/>')
    text(85, 27, "Grand potentials (Ha)")
    text(85, 235, "Insertion gain (Ha)")
    for value in (0, -1, -2):
        text(77, top(value) + 5, str(value), "end")
    for value in (0, F(1, 2), 1):
        text(77, bottom(value) + 5, f"{float(value):g}", "end")
    for mu in (F(-3, 2), F(-1), F(-1, 2), F(0)):
        svg.append(f'<path d="M{x(mu):.2f} 348 v5" stroke="#222"/>')
        text(x(mu), 371, f"{float(mu):g}", "middle")
    text(360, 397, "Electron chemical potential \u03bc (Ha)", "middle")
    values = [(envelope(PRE, mu)[0], envelope(POST, mu)[0]) for mu in knots]
    series = (([a for a, b in values], top, "#2458a0", "Precursor \u03a9\u2212"),
              ([b for a, b in values], top, "#bd4a16", "Product \u03a9+"),
              ([a - b for a, b in values], bottom, "#237045", None))
    for index, (energies, y, color, label) in enumerate(series):
        points = " ".join(f"{x(mu):.2f},{y(value):.2f}" for mu, value in zip(knots, energies))
        dash = ' stroke-dasharray="7 4"' if index == 0 else ""
        svg.append(f'<polyline points="{points}" fill="none" stroke="{color}" stroke-width="2.5"{dash}/>')
        if label:
            key = 345 + 148 * index
            svg.append(f'<path d="M{key} 23 h22" stroke="{color}" stroke-width="2.5"{dash}/>')
            text(key + 28, 27, label)
    return "\n".join([*svg, "</svg>", ""])


if __name__ == "__main__":
    knots = sorted(switches(PRE) | switches(POST))
    print("| Open interval for mu (Ha) | N_- | N_+ | S_res' |")
    print("| --- | ---: | ---: | ---: |")
    labels = ["-inf", *(f"{float(mu):.2f}" for mu in knots), "0"]
    for i, (left, right) in enumerate(zip([LEFT, *knots], [*knots, RIGHT])):
        mu = (left + right) / 2
        _, (n_pre,) = envelope(PRE, mu)
        _, (n_post,) = envelope(POST, mu)
        print(f"| ({labels[i]}, {labels[i + 1]}) | {n_pre} | {n_post} | {n_post - n_pre} |")
    diff = envelope(PRE, F(-1, 2))[0] - envelope(POST, F(-1, 2))[0]
    print(f"S_res(-0.50) = {float(diff):.2f} Ha")
    Path(__file__).with_name("charge_switch.svg").write_bytes(
        figure([LEFT, *knots, RIGHT]).encode("utf-8"))

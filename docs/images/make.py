#!/usr/bin/env python3
"""Draws the README's figures from the engine's own answers.

Build the command first, then run this from the repository root:

    blood build newtonic_cli.main -o dist/newtonic
    python3 docs/images/make.py

Every curve and every moving shape is the output of a `newtonic` tool. Nothing is sketched by hand
except the logo. Needs only Python's standard library.
"""

import json
import math
import subprocess
from pathlib import Path

HERE = Path(__file__).parent
NEWTONIC = str(HERE.parent.parent / "dist" / "newtonic")
THEMES = {
    "light": dict(bg="#ffffff", ink="#191919", soft="#666666", grid="#e6e6e6", a="#257de0", b="#f47230", c="#00b894"),
    "dark": dict(bg="#191919", ink="#efefef", soft="#9c9c9c", grid="#333333", a="#338ced", b="#e76624", c="#00a888"),
}
FONT = "font-family=\"system-ui,-apple-system,'Segoe UI',Helvetica,Arial,sans-serif\""


def call(tool, **args):
    out = subprocess.run([NEWTONIC, "call", tool], input=json.dumps(args), capture_output=True, text=True)
    result = json.loads(out.stdout)
    if "error" in result:
        raise SystemExit(f"{tool}: {result['error']}")
    return result


def sweep(tool, steps):
    """Many calls to one tool, as plans of up to 64 steps."""
    out = []
    for i in range(0, len(steps), 64):
        part = [{"id": f"s{k}", "tool": tool, "args": a} for k, a in enumerate(steps[i : i + 64])]
        run = subprocess.run([NEWTONIC, "plan"], input=json.dumps({"steps": part}), capture_output=True, text=True)
        result = json.loads(run.stdout)
        if "error" in result:
            raise SystemExit(f"{tool}: {result['error']}")
        out += [result[p["id"]] for p in part]
    return out


def text(x, y, s, fill, size=13, anchor="start", weight=400):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{fill}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}">{s}</text>'


def path(points, color, extra=""):
    d = "M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" {extra}/>'


def frame(t, w, h, alt, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{alt}" {FONT}>'
        f'<rect width="{w}" height="{h}" rx="10" fill="{t["bg"]}"/>{body}</svg>\n'
    )


def save(name, draw):
    for mode, t in THEMES.items():
        (HERE / f"{name}-{mode}.svg").write_text(draw(t))
    print(name)


def chart(t, title, note, xs, ys, xticks, yticks, xlabel, series, labels):
    """A line chart. `series` holds (points, colour); `labels` holds (x, y, text, colour or None)."""
    w, h, left, right, top, bottom = 560, 340, 58, 22, 74, 48
    px = lambda x: left + (x - xs[0]) / (xs[1] - xs[0]) * (w - left - right)
    py = lambda y: h - bottom - (y - ys[0]) / (ys[1] - ys[0]) * (h - top - bottom)
    out = [text(20, 30, title, t["ink"], 16, weight=600), text(20, 51, note, t["soft"], 13)]
    for y, s in yticks:
        out.append(f'<line x1="{left}" x2="{w - right}" y1="{py(y):.1f}" y2="{py(y):.1f}" stroke="{t["grid"]}"/>')
        out.append(text(left - 8, py(y) + 4, s, t["soft"], 12, "end"))
    for x, s in xticks:
        out.append(text(px(x), h - bottom + 19, s, t["soft"], 12, "middle"))
    out.append(text((left + w - right) / 2, h - 10, xlabel, t["soft"], 12, "middle"))
    for points, color in series:
        out.append(path([(px(x), py(y)) for x, y in points], t[color]))
    for x, y, s, color in labels:
        if color:
            out.append(f'<line x1="{px(x):.1f}" x2="{px(x) + 16:.1f}" y1="{py(y) - 4:.1f}" y2="{py(y) - 4:.1f}" stroke="{t[color]}" stroke-width="3" stroke-linecap="round"/>')
        out.append(text(px(x) + (22 if color else 0), py(y), s, t["ink"], 12.5))
    return frame(t, w, h, f"{title}. {note}", "".join(out))


def tower():
    """A ball knocks over a stack of boxes: `simulate_solids`, 1/50 s of motion between frames."""
    box = lambda x, y: {"size": [0.6, 0.6, 0.6], "mass": 1, "position": [x, y, 0]}
    state = [box(0.62 * (i - (4 - row) / 2 + 0.5) + 3.2, 0.3 + 0.6 * row) for row in range(4) for i in range(4 - row)]
    state.append({"radius": 0.42, "mass": 9, "position": [-1.6, 1.3, 0], "velocity": [9, 1.6, 0]})
    floor = [{"point": [0, 0, 0], "normal": [0, 1, 0]}]
    frames, each, fps = [state], 0.004, 50
    for _ in range(110):
        r = call("simulate_solids", solids=frames[-1], planes=floor, dt=each, steps=5, friction=0.5, restitution=0.1)
        frames.append(r["solids"])
    # Hold the last frame for a while before starting again.
    total = len(frames) / fps + 1.4
    keys = [i / fps / total for i in range(len(frames))] + [1]
    times = ";".join(f"{k:.4f}" for k in keys)

    def draw(t):
        w, h, scale = 860, 300, 82
        px, py = lambda x: 150 + x * scale, lambda y: h - 34 - y * scale
        out = [text(24, 34, "simulate_solids", t["ink"], 16, weight=600), text(24, 55, "Contacts, friction and stacking, played at real speed", t["soft"])]
        out.append(f'<line x1="0" x2="{w}" y1="{h - 33}" y2="{h - 33}" stroke="{t["soft"]}" stroke-width="1.5"/>')
        for i in range(len(state)):
            at = [f[i] for f in frames] + [frames[-1][i]]
            turns, last = [], 0.0
            for s in at:
                angle = -math.degrees(s.get("rotation", [0, 0, 0])[2])
                # The engine gives an angle between -pi and pi; unwrap it so the drawing does not spin back.
                last += (angle - last + 180) % 360 - 180
                turns.append(last)
            move = ";".join(f"{px(s['position'][0]):.1f},{py(s['position'][1]):.1f}" for s in at)
            anim = lambda kind, values, extra="": f'<animateTransform attributeName="transform" type="{kind}" values="{values}" keyTimes="{times}" dur="{total:.2f}s" repeatCount="indefinite" {extra}/>'
            if i < len(state) - 1:
                side = 0.6 * scale - 2
                shape = f'<rect x="{-side / 2:.1f}" y="{-side / 2:.1f}" width="{side:.1f}" height="{side:.1f}" rx="4" fill="{t["a"]}"/>'
            else:
                r = 0.42 * scale
                shape = f'<circle r="{r - 1:.1f}" fill="{t["b"]}"/><line x2="{r * 0.72:.1f}" stroke="{t["bg"]}" stroke-width="3" stroke-linecap="round"/>'
            first = f'{px(at[0]["position"][0]):.1f},{py(at[0]["position"][1]):.1f}'
            out.append(f'<g transform="translate({first})">{anim("translate", move)}<g>{anim("rotate", ";".join(f"{a:.1f}" for a in turns))}{shape}</g></g>')
        return frame(t, w, h, "A heavy ball knocks over a pyramid of ten boxes", "".join(out))

    save("tower", draw)


def figure_eight():
    """Three equal masses chase each other round one curve (Chenciner and Montgomery, 2000)."""
    vx, vy = 0.93240737, 0.86473146
    x, y = 0.97000436, 0.24308753
    bodies = [
        {"mass": 1, "position": [x, -y, 0], "velocity": [vx / 2, vy / 2, 0]},
        {"mass": 1, "position": [-x, y, 0], "velocity": [vx / 2, vy / 2, 0]},
        {"mass": 1, "position": [0, 0, 0], "velocity": [-vx, -vy, 0]},
    ]
    period, n = 6.32591398, 120
    frames = [bodies]
    for _ in range(n):
        frames.append(call("nbody", bodies=frames[-1], dt=period / n / 20, steps=20, big_g=1)["bodies"])

    def draw(t):
        w, h, scale = 560, 340, 205
        at = lambda p: (w / 2 + p[0] * scale, 210 - p[1] * scale)
        out = [text(20, 30, "nbody: three bodies on one figure eight", t["ink"], 16, weight=600), text(20, 51, "Equal masses under their own gravity. One lap takes 6.326 time units.", t["soft"])]
        out.append(path([at(f[0]["position"]) for f in frames], t["grid"]))
        for i, c in enumerate("abc"):
            points = [at(f[i]["position"]) for f in frames]
            out.append(f'<circle r="9" fill="{t[c]}" stroke="{t["bg"]}" stroke-width="2" cx="{points[0][0]:.1f}" cy="{points[0][1]:.1f}">')
            for k, name in enumerate(("cx", "cy")):
                out.append(f'<animate attributeName="{name}" values="{";".join(f"{p[k]:.1f}" for p in points)}" dur="6s" repeatCount="indefinite"/>')
            out.append("</circle>")
        return frame(t, w, h, "Three equal masses follow the same figure-eight path", "".join(out))

    save("figure-eight", draw)


def shock_tube():
    n = 400
    places = [-0.5 + i / n for i in range(n + 1)]
    gas = sweep("shock_tube", [dict(left_density=1, left_pressure=1, right_density=0.125, right_pressure=0.1, position=x, time=0.2) for x in places])
    points = [(x, g["density"]) for x, g in zip(places, gas)]
    save("shock-tube", lambda t: chart(
        t, "shock_tube: a membrane bursts", "Density along Sod's tube, 0.2 time units later (exact solution)",
        (-0.5, 0.5), (0, 1.1), [(x, f"{x:g}") for x in (-0.5, -0.25, 0, 0.25, 0.5)], [(y, f"{y:g}") for y in (0, 0.5, 1)],
        "Distance from the membrane", [(points, "a")],
        [(-0.13, 0.86, "expansion fan", None), (0.02, 0.49, "expanded gas", None), (0.2, 0.33, "contact", None), (0.37, 0.18, "shock", None)],
    ))


def coating():
    waves = [380 + 2 * i for i in range(201)]
    bare = sweep("film_reflection", [dict(n1=1, n2=1.52, wavelength=w * 1e-9) for w in waves])
    film = [{"index": 1.38, "thickness": 550e-9 / 4 / 1.38}]
    one = sweep("film_reflection", [dict(n1=1, n2=1.52, films=film, wavelength=w * 1e-9) for w in waves])
    line = lambda r: [(w, 100 * x["s"]) for w, x in zip(waves, r)]
    save("coating", lambda t: chart(
        t, "film_reflection: why lenses are coated", "Light reflected by glass at normal incidence, %",
        (380, 780), (0, 5), [(x, str(x)) for x in (400, 500, 600, 700)], [(y, str(y)) for y in range(6)],
        "Wavelength, nm", [(line(bare), "a"), (line(one), "b")],
        [(590, 4.45, "bare glass", "a"), (590, 2.2, "100 nm of MgF₂", "b")],
    ))


def tunnelling():
    # From above zero up to the top of the barriers.
    energies = [0.02 + 0.98 * i / 1500 for i in range(1500)]
    layers = dict(potential=[1, 0, 1], width=[5e-10, 1.5e-9, 5e-10])
    double = sweep("tunnelling", [dict(energy=e, **layers) for e in energies])
    single = sweep("tunnelling", [dict(energy=e, potential=[1], width=[1e-9]) for e in energies])
    line = lambda r: [(e, math.log10(x["transmission"])) for e, x in zip(energies, r)]
    save("tunnelling", lambda t: chart(
        t, "tunnelling: a gap makes barriers transparent", "Chance that an electron passes 1 nm of 1 eV barrier",
        (0, 1), (-6, 0.3), [(x, f"{x:g}") for x in (0, 0.25, 0.5, 0.75, 1)], [(0, "1"), (-2, "10⁻²"), (-4, "10⁻⁴"), (-6, "10⁻⁶")],
        "Energy, eV", [(line(single), "b"), (line(double), "a")],
        [(0.42, -4.75, "split in two, 1.5 nm apart", "a"), (0.42, -5.4, "in one piece", "b")],
    ))


def banner():
    def draw(t):
        w, h = 860, 220
        cx, cy = 150, 110
        # The logo: an apple-sized dot on an orbit round a bigger one.
        out = [f'<g transform="rotate(-24 {cx} {cy})"><ellipse cx="{cx}" cy="{cy}" rx="84" ry="34" fill="none" stroke="{t["soft"]}" stroke-width="3"/></g>']
        out.append(f'<circle cx="{cx}" cy="{cy}" r="27" fill="{t["a"]}"/>')
        a = math.radians(-24)
        ox, oy = 84 * math.cos(-0.5), 34 * math.sin(-0.5)
        out.append(f'<circle cx="{cx + ox * math.cos(a) - oy * math.sin(a):.1f}" cy="{cy + ox * math.sin(a) + oy * math.cos(a):.1f}" r="11" fill="{t["b"]}" stroke="{t["bg"]}" stroke-width="3"/>')
        out.append(text(290, 118, "Newtonic", t["ink"], 72, weight=700))
        out.append(text(294, 156, "Physics that programs and AI agents can trust", t["soft"], 21))
        return frame(t, w, h, "Newtonic: physics that programs and AI agents can trust", "".join(out))

    save("banner", draw)


if __name__ == "__main__":
    for make in (banner, tower, figure_eight, shock_tube, coating, tunnelling):
        make()

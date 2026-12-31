"""Render release plates from Newtonic CLI states. Requires NumPy, Matplotlib and FFmpeg."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection, PolyCollection
from matplotlib.colors import LinearSegmentedColormap
import numpy as np
from make import HERE, NEWTONIC, sweep, call

INK, MUTED, RULE, PAPER = "#102c48", "#516b80", "#d3e2e9", "#f7fafc"
BLUE, TEAL, HOT, GOLD = "#295ed5", "#008e91", "#df4828", "#ed962b"
CM = LinearSegmentedColormap.from_list("water", ["#292f94", "#2569cf", "#46bed0", "#edf7f6", "#ffcd76", "#f66036", "#a32148"])
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 12, "text.color": INK,
                     "axes.edgecolor": RULE, "axes.labelcolor": MUTED, "axes.facecolor": PAPER,
                     "xtick.color": MUTED, "ytick.color": MUTED, "figure.facecolor": PAPER})


def page():
    return plt.figure(figsize=(12, 5.2), dpi=100)


def label(fig, x, y, text, size=12, color=INK, bold=False, mono=False, **kw):
    return fig.text(x, y, text, size=size, color=color, weight="bold" if bold else "normal",
                    family="DejaVu Sans Mono" if mono else "DejaVu Sans", **kw)


def panel(fig, box):
    ax = fig.add_axes(box)
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0, pad=6, labelsize=11)
    ax.grid(color=RULE, linewidth=.8)
    ax.set_axisbelow(True)
    return ax


def render(fig, name, frames, draw, still):
    """Use a single palette for stable grid lines and avoid dithering the background."""
    with tempfile.TemporaryDirectory() as tmp:
        for i in range(frames):
            draw(i)
            fig.savefig(Path(tmp) / f"{i:03}.png", dpi=85 if name == "membrane" else 100)
            if i == still:
                fig.savefig(HERE / (name + ".png"), dpi=150)
        base = ["ffmpeg", "-v", "error", "-y", "-framerate", "20", "-i", tmp + "/%03d.png"]
        palette = tmp + "/colors.png"
        subprocess.run(base + ["-vf", "palettegen=stats_mode=full", palette], check=True)
        subprocess.run(base + ["-i", palette, "-lavfi", "paletteuse=dither=none:diff_mode=rectangle",
                               "-loop", "0", str(HERE / (name + ".gif"))], check=True)
    plt.close(fig)


def orbit():
    # Preserve continuity across the plan runner's 64-step batches.
    points = [[1., 1., 1.]]
    for _ in range(100):
        steps = []
        for i in range(64):
            args = {k: (points[-1][j] if not i else {"$ref": f"s{i-1}.{k}"}) for j, k in enumerate("xyz")}
            args.update(sigma=10, rho=28, beta=8/3, time=.0125)
            steps.append(dict(id=f"s{i}", tool="lorenz_convection", args=args))
        data = json.loads(subprocess.check_output([NEWTONIC, "plan"], input=json.dumps(dict(steps=steps)), text=True))
        points.extend([[data[s["id"]][k] for k in "xyz"] for s in steps])
    xyz = np.array(points)
    x, y, z = xyz.T
    # Orthographic projection, with a small yaw and elevation.
    u, v = .94*x + .341*y, .972*z - .235*(.94*y - .341*x)
    fig = page()
    ax = fig.add_axes([.395, .025, .59, .95])
    ax.set(xlim=(-27, 27), ylim=(-2, 53))
    ax.axis("off")
    for a in range(-25, 26, 5):
        ax.plot([a, a], [1, 50], color=RULE, lw=.45, alpha=.7)
    for b in range(5, 51, 5):
        ax.plot([-25, 25], [b, b], color=RULE, lw=.45, alpha=.7)
    line = np.column_stack([u, v])
    segments = np.stack([line[:-1], line[1:]], axis=1)
    colors = LinearSegmentedColormap.from_list("stream", ["#00aaa1", "#1479d5", "#413697"])
    ax.add_collection(LineCollection(segments[1100:], colors=colors(np.clip(z[1100:-1]/45, 0, 1)),
                                     linewidth=.9, alpha=.47))
    trail = LineCollection([], linewidth=2.7, capstyle="round")
    ax.add_collection(trail)
    head, = ax.plot([], [], "o", markersize=10, color=HOT, mec="white", mew=2)
    label(fig, .045, .862, "NEWTONIC   /   0.3.0", 13, BLUE, True, True)
    label(fig, .04, .684, "Newtonic", 55, INK, True)
    label(fig, .046, .595, "Physics and chemistry in Blood", 17, MUTED)
    label(fig, .046, .443, "Lorenz convection", 15, INK, True)
    stamp = label(fig, .363, .445, "", 12, HOT, True, True, ha="right")
    trace = panel(fig, [.047, .18, .315, .216])
    start, end = 2400, 3360
    trace.set(xlim=(start/80, end/80), ylim=(-20, 20), yticks=[], xticks=[30, 33, 36, 39, 42])
    trace.axhline(0, color=RULE)
    trace.plot(np.arange(start, end+1)/80, x[start:end+1], lw=1.65, color=BLUE)
    cursor = trace.axvline(0, color=HOT, lw=1.1)
    marker, = trace.plot([], [], "o", color=HOT, mec="white", ms=7)
    label(fig, .046, .055, "Circulation x  /  scaled time", 11, MUTED)
    label(fig, .964, .055, "σ = 10     ρ = 28     β = 8/3", 12, MUTED, False, True, ha="right")

    def draw(i):
        k = start + i*6
        trail.set_segments(segments[k-115:k])
        trail.set_color([(0.87, .23, .09, a) for a in np.linspace(.03, 1, 115)])
        head.set_data([u[k]], [v[k]])
        stamp.set_text(f"t {k/80:05.2f}")
        cursor.set_xdata([k/80]*2)
        marker.set_data([k/80], [x[k]])
    render(fig, "lorenz", 161, draw, 88)


def heading(fig, index, name, subtitle):
    label(fig, .04, .91, index, 12, BLUE, True, True)
    label(fig, .038, .805, name, 27, INK, True)
    label(fig, .041, .732, subtitle, 13, MUTED)
    return label(fig, .96, .83, "", 18, HOT, True, True, ha="right")


def membrane():
    n = 49
    grid = np.linspace(0, 1, n)
    x, y = np.meshgrid(grid, grid)
    z = sum(a*np.sin(i*np.pi*x)*np.sin(j*np.pi*y)
            for i, j, a in [(2, 3, .51), (4, 2, .38), (1, 1, .23), (3, 5, .17)])
    z[[0, -1], :] = z[:, [0, -1]] = 0
    times = np.linspace(0, .014, 91)
    frames = [z]
    for t in times[1:]:
        out = call("vibrating_membrane", columns=n, width=1, height=1, speed=100,
                   displacement=(z/1000).ravel().tolist(), time=t)
        frames.append(np.array(out["displacement"]).reshape(n, n)*1000)
    fig = page()
    clock = heading(fig, "01   /   WAVE MECHANICS", "Interference on a square membrane",
                    "Fixed edges    ·    1 m × 1 m    ·    Wave speed 100 m/s    ·    49 × 49 nodes")
    surface = fig.add_axes([.012, .065, .627, .62])
    surface.axis("off")
    surface.set(xlim=(-1.53, 1.53), ylim=(-1.2, 1.23))
    u = 1.65*(x-.5) - 1.1*(y-.5)
    v = .58*(x-.5) + .88*(y-.5)
    for j in range(0, n, 6):
        surface.plot(u[j], v[j]-.31, lw=.8, color=RULE)
        surface.plot(u[:, j], v[:, j]-.31, lw=.8, color=RULE)
    mesh = PolyCollection([], edgecolor="#183f6266", linewidth=.42)
    surface.add_collection(mesh)
    plane = fig.add_axes([.676, .16, .245, .55])
    plane.axis("off")
    image = plane.imshow(z, origin="lower", cmap=CM, vmin=-1.2, vmax=1.2, interpolation="bilinear")
    legend = fig.add_axes([.932, .16, .012, .55])
    bar = fig.colorbar(image, cax=legend, ticks=[-1.2, -.6, 0, .6, 1.2])
    bar.ax.tick_params(labelsize=10, length=0)
    label(fig, .339, .065, "Surface  /  vertical displacement magnified", 12, MUTED, ha="center")
    label(fig, .805, .065, "Displacement (mm)", 12, MUTED, ha="center")
    # Project the four vertices of each cell and draw back to front.
    ids = np.arange(n*n).reshape(n, n)[:-1, :-1].ravel()
    quads = ids[:, None] + [0, 1, n+1, n]
    quads = quads[np.argsort(-v.ravel()[ids])]
    def draw(i):
        h = frames[i]
        mesh.set_verts(np.stack([u, v+.54*h], axis=-1).reshape(-1, 2)[quads])
        mesh.set_facecolors(CM(.5+h.ravel()[quads].mean(axis=1)/2.4))
        image.set_data(h)
        clock.set_text(f"{times[i]*1000:05.2f} ms")
    render(fig, "membrane", len(times), draw, 30)


def quantum():
    t = np.linspace(0, 4, 161)
    offsets = np.linspace(-2, 2, 81)
    rows = sweep("rabi_motion", [dict(drive=np.pi, time=s, detuning=r*np.pi) for r in offsets for s in t])
    states = np.array([[r[k] for k in "xyz"] for r in rows]).reshape(len(offsets), len(t), 3)
    assert np.max(np.abs(np.linalg.norm(states, axis=2)-1)) < 1e-7
    probability = (1 + states[:, :, 2])/2
    fig = page()
    clock = heading(fig, "02   /   QUANTUM DYNAMICS", "Driving a two-level system",
                    "Bloch trajectories    ·    Drive π rad/s    ·    81 frequency offsets    ·    Initial ground state")
    left = fig.add_axes([.025, .085, .34, .61])
    left.set(xlim=(-1.25, 1.25), ylim=(-1.19, 1.19), aspect="equal")
    left.axis("off")

    def project(x, y, z):
        return .8*x + .6*y, -.6*.32*x + .8*.32*y + np.sqrt(1-.32**2)*z

    a = np.linspace(0, 2*np.pi, 300)
    left.fill(np.cos(a), np.sin(a), color="#eaf2f7")
    for s in np.linspace(-.8, .8, 9):
        r = np.sqrt(1-s*s)
        left.plot(*project(r*np.cos(a), r*np.sin(a), s), color="#b8cddc", lw=.75)
    for b in np.arange(8)*np.pi/8:
        left.plot(*project(np.cos(b)*np.cos(a), np.sin(b)*np.cos(a), np.sin(a)), color="#b8cddc", lw=.75)
    left.plot(np.cos(a), np.sin(a), color="#829fb4")
    left.text(0, 1.08, "excited", ha="center", color=MUTED, fontsize=11)
    left.text(0, -1.15, "ground", ha="center", color=MUTED, fontsize=11)
    chart = panel(fig, [.463, .20, .455, .464])
    chart.grid(False)
    image = chart.imshow(probability, extent=(-.0125, 4.0125, -2.025, 2.025), origin="lower",
                         aspect="auto", interpolation="bilinear", cmap="magma", vmin=0, vmax=1)
    chart.set(xlim=(0, 4), ylim=(-2, 2), xlabel="Time (s)", ylabel="Detuning / drive")
    legend = fig.add_axes([.932, .2, .011, .464])
    fig.colorbar(image, cax=legend, ticks=[0, .5, 1])
    label(fig, .463, .684, "Excited fraction", 12, INK, True)
    cursor = chart.axvline(0, color="white", lw=1.7)
    artists = []
    for row, color, title, pos in [(40, BLUE, "Resonant", .051), (60, TEAL, "Detuned", .208)]:
        px, py = project(*states[row].T)
        left.plot(px, py, lw=2, color=color)
        arrow, = left.plot([], [], "-o", color=color, lw=2.6, ms=9, mec=PAPER, markevery=[1])
        dot, = chart.plot([], [], "o", color=color, mec="white", mew=1.5, ms=9)
        text = label(fig, pos, .046, "", 12, color, True, True)
        artists.append((row, title, px, py, arrow, dot, text))

    def draw(i):
        clock.set_text(f"{t[i]:.3f} s")
        cursor.set_xdata([t[i]]*2)
        for row, title, px, py, arrow, dot, text in artists:
            arrow.set_data([0, px[i]], [0, py[i]])
            dot.set_data([t[i]], [offsets[row]])
            text.set_text(f"{title} {probability[row, i]:.2f}")
    render(fig, "bloch", len(t), draw, 34)


def chemistry():
    t = np.linspace(0, 5, 126)
    rows = sweep("reaction_cascade", [dict(initial=1, first=1, second=.75, side=.25, time=s) for s in t])
    conc = np.array([[r[k] for k in ("reactant", "intermediate", "product", "byproduct")] for r in rows])
    assert np.max(np.abs(conc.sum(axis=1) - 1)) < 1e-8
    fig = page()
    clock = heading(fig, "03   /   REACTION DYNAMICS", "Where does the intermediate go?",
                    "First-order branching    ·    Initial concentration 1 mol/m³    ·    Product selectivity 3 : 1")
    colors = [BLUE, HOT, TEAL, "#8054b6"]
    chart = panel(fig, [.067, .166, .464, .47])
    chart.set(xlim=(0, 5), ylim=(0, 1), xlabel="Time (s)", yticks=np.linspace(0, 1, 6))
    label(fig, .066, .662, "Concentration (mol/m³)", 12, INK, True)
    chart.axvline(1, ls="--", color="#acbcca")
    chart.text(1.10, .89, "B peaks at 1 s", fontsize=12, color=HOT)
    node = fig.add_axes([.565, .125, .427, .56])
    node.set(xlim=(0, 10), ylim=(0, 6))
    node.axis("off")
    locations = np.array([[1.25, 3], [4.65, 3], [8.5, 4.57], [8.5, 1.43]])
    for j, k, rate in [(0, 1, "1.00"), (1, 2, "0.75"), (1, 3, "0.25")]:
        start, end = locations[j], locations[k]
        node.annotate("", end, start, arrowprops=dict(arrowstyle="-|>", lw=1.8, color="#7f97ae",
                                                     shrinkA=31, shrinkB=31, mutation_scale=14))
        middle = (start + end)/2
        node.text(middle[0], middle[1]+(.34 if k != 3 else -.55), rate, ha="center", fontsize=11, color=MUTED)
    label(fig, .775, .066, "Rate constants (s⁻¹)   ·   Disc area ∝ concentration", 11, MUTED, ha="center")
    cursor = chart.axvline(0, color=INK, lw=1)
    artists = []
    for j, (color, (x, y)) in enumerate(zip(colors, locations)):
        chart.plot(t, conc[:, j], color=color, lw=1.5, alpha=.3)
        line, = chart.plot([], [], color=color, lw=2.6)
        dot, = chart.plot([], [], "o", color=color, mec="white", ms=8)
        node.scatter(x, y, s=3200, color="white", edgecolor=color, lw=1.5)
        fill = node.scatter(x, y, s=0, color=color, alpha=.38, linewidth=0, zorder=3)
        node.text(x, y, "ABCD"[j], ha="center", va="center", size=16, weight="bold", zorder=4)
        value = node.text(x, y-1.16, "", ha="center", fontsize=13, color=color, family="monospace", weight="bold")
        artists.append((line, dot, fill, value))

    def draw(i):
        cursor.set_xdata([t[i]]*2)
        clock.set_text(f"{t[i]:.2f} s")
        for j, (line, dot, fill, value) in enumerate(artists):
            line.set_data(t[:i+1], conc[:i+1, j])
            dot.set_data([t[i]], [conc[i, j]])
            fill.set_sizes([3200*conc[i, j]])
            value.set_text(f"{conc[i, j]:.3f}")
    render(fig, "branching", len(t), draw, 39)


if __name__ == "__main__":
    plates = {"lorenz": orbit, "membrane": membrane, "bloch": quantum, "branching": chemistry}
    for name in sys.argv[1:] or plates:
        plates[name]()

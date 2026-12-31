"""Generate the release gallery from Newtonic data using Matplotlib and FFmpeg."""
import math
import subprocess
import matplotlib
matplotlib.use("Agg")
from matplotlib import pyplot as plt
from make import HERE, sweep

INK, SOFT, BLUE, GOLD, BG = "#f3f7ff", "#a8b9cc", "#52d5ff", "#ffae66", "#0e1c30"
plt.rcParams.update({"font.size": 11, "text.color": INK, "axes.facecolor": BG,
                     "figure.facecolor": BG, "xtick.color": SOFT, "ytick.color": SOFT,
                     "svg.fonttype": "path", "svg.hashsalt": "newtonic"})


def chart(slug, title, caption, x, series, xlabel, animate=False):
    fig = plt.figure(figsize=(7.2, 4.3), dpi=100)
    ax = fig.add_axes([0.105, 0.20, 0.84, 0.48])
    fig.text(.057, .875, title, fontsize=19, weight="bold")
    fig.text(.058, .79, caption, color=SOFT)
    ax.set_xlabel(xlabel, color=SOFT, labelpad=8)
    ax.tick_params(length=0, pad=7)
    ax.spines[:].set_visible(False)
    ax.grid(axis="y", color="#294059", linewidth=.8)
    ax.set_xlim(x[0], x[-1])
    ax.margins(y=.12)
    for i, (name, values) in enumerate(series):
        color = [BLUE, GOLD][i]
        fig.text(.58 + i * .20, .723, name, color=color, weight="bold", fontsize=10)
        ax.plot(x, values, color=color, lw=2.5, alpha=.36 if animate else 1)
    if not animate:
        fig.savefig(HERE / (slug + ".svg"), metadata={"Date": None})
        svg = HERE / (slug + ".svg")
        svg.write_text("\n".join(line.rstrip() for line in svg.read_text().splitlines()) + "\n")
    else:
        marks = [(ax.plot([], [], lw=2.6, color=c)[0],
                  ax.plot([], [], "o", ms=9, color=c, mec=BG)[0]) for c in (BLUE, GOLD)]
        cmd = ["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba",
               "-s", "720x430", "-r", "16", "-i", "-", "-filter_complex",
               "split[a][b];[a]palettegen=max_colors=96[p];[b][p]paletteuse=dither=none",
               "-loop", "0", str(HERE / (slug + ".gif"))]
        with subprocess.Popen(cmd, stdin=subprocess.PIPE) as proc:
            for j in range(len(x) + 10):
                k = min(j + 1, len(x))
                for (_, values), (line, dot) in zip(series, marks):
                    line.set_data(x[:k], values[:k])
                    dot.set_data(x[k-1:k], values[k-1:k])
                fig.canvas.draw()
                proc.stdin.write(fig.canvas.buffer_rgba())
        if proc.returncode:
            raise SystemExit("GIF encoding failed")
    plt.close(fig)


def gallery():
    t = [i / 32 for i in range(97)]
    states = sweep("rabi_motion", [dict(time=s, drive=math.pi, detuning=d)
                                  for d in (0, math.pi) for s in t])
    prob = [(row["z"] + 1) / 2 for row in states]
    chart("rabi", "Driven quantum states", "Excited fraction under a resonant or detuned drive",
          t, [("Resonant", prob[:len(t)]), ("Detuned", prob[len(t):])], "Time (s)", True)
    t = [i / 20 for i in range(101)]
    states = sweep("reaction_cascade", [dict(time=s, initial=1, first=1, second=.75, side=.25) for s in t])
    chart("cascade", "A transient intermediate", "Concentration (mol/m³) as A becomes B, then C or D",
          t, [("B · transient", [r["intermediate"] for r in states]),
              ("C · product", [r["product"] for r in states])], "Time (s)", True)
    freq = list(range(110, 211))
    states = sweep("series_impedance", [dict(resistance=r, inductance=.1, capacitance=1e-5,
                                            frequency=f, voltage=10) for r in (10, 20) for f in freq])
    power = [r["power"] for r in states]
    chart("resonance", "Resonance and resistance", "Mean power (W) in a series RLC circuit at 10 V RMS",
          freq, [("10 Ω", power[:len(freq)]), ("20 Ω", power[len(freq):])], "Frequency (Hz)")
    ph = [i / 10 for i in range(141)]
    states = sweep("diprotic_speciation", [dict(total=1, ph=p, first=4, second=8) for p in ph])
    chart("speciation", "A diprotic acid in solution", "Mole fractions at fixed pH for pKa values of 4 and 8",
          ph, [("Monoanion", [r["single"] for r in states]),
               ("Dianion", [r["double_anion"] for r in states])], "pH")


if __name__ == "__main__":
    gallery()

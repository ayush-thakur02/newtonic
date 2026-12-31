"""Draw the README evidence figures using the CLI and saved benchmark output."""
from atlas import HERE, INK, BLUE, HOT, MUTED, TEAL, label, panel, plt, np, call


def convergence():
    steps = 2**np.arange(4, 11)
    errors, drift = [], []
    for n in steps:
        result = call("nbody", bodies=[dict(mass=.5, position=[x, 0, 0], velocity=[0, x, 0])
                                       for x in [-.5, .5]], big_g=1, dt=2*np.pi/n, steps=int(n))
        distance = np.linalg.norm(np.array(result["bodies"][0]["position"])-[-.5, 0, 0])
        errors.append(distance/.5)
        drift.append(abs(result["energy_drift"]))
        print(n, errors[-1], drift[-1])
    fig = plt.figure(figsize=(12, 4.1))
    label(fig, .045, .875, "One orbit, two error measures", 23, INK, True)
    ax = panel(fig, [.084, .174, .56, .58])
    ax.set(yscale="log", xticks=range(7), xticklabels=steps, xlabel="Steps per orbit",
           ylim=(1e-17, 1), yticks=[1, 1e-4, 1e-8, 1e-12, 1e-16])
    ax.plot(errors, "o-", lw=2.5, color=BLUE)
    ax.plot(drift, "o-", lw=2.5, color=HOT)
    label(fig, .69, .67, "Position error / radius", 15, BLUE, True)
    label(fig, .69, .50, "Halving the step cuts the return\nerror by about a factor of 16.", 13, MUTED)
    label(fig, .69, .32, "Absolute energy drift", 15, HOT, True)
    label(fig, .69, .15, "Near rounding precision at 64 steps,\nyet position error is still 0.054%.", 12, MUTED)
    fig.savefig(HERE / "convergence.png", dpi=150)
    plt.close(fig)


def timing():
    data = {}
    for line in (HERE.parent / "benchmarks/v0.3.0.txt").read_text().splitlines():
        if line.startswith("newtonic_bench."):
            key, median, p95, *_ = line.split()
            data[key.split("bench_")[-1]] = (float(median)/1e6, float(p95)/1e6)
    fig = plt.figure(figsize=(12, 3.8))
    label(fig, .042, .85, "Gravity step time", 23, INK, True)
    label(fig, .55, .86, "Direct pairs", 14, BLUE, True)
    label(fig, .71, .86, "Barnes–Hut", 14, TEAL, True)
    label(fig, .873, .86, "│ p95", 13, INK)
    ax = panel(fig, [.16, .23, .78, .5])
    ax.set(ylim=(-.52, 1.52), xlim=(0, 14), yticks=[0, 1], yticklabels=["2,000 bodies", "1,000 bodies"],
           xlabel="Milliseconds per Verlet step  /  lower is faster")
    ax.grid(False, axis="y")
    for idx, size in enumerate([2000, 1000]):
        for method, offset, color in [("", .195, BLUE), ("tree_", -.195, TEAL)]:
            median, p95 = data[f"nbody_{method}{size}"]
            y = idx+offset
            ax.barh(y, median, height=.27, color=color)
            ax.plot([median, p95], [y, y], lw=1.2, color=INK)
            ax.plot(p95, y, "|", ms=13, color=INK)
            ax.text(p95+.14, y, f"{median:.2f}", va="center", fontsize=12, color=color, weight="bold")
    fig.savefig(HERE / "timing.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    convergence()
    timing()

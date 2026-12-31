# Reproduce the README figures

Use the v0.3.0 CLI at `dist/newtonic` or build it from the repository root.
The plots use NumPy, Matplotlib and FFmpeg. Frames are rendered locally from
the simulator's JSON output. No external images or precomputed trajectories are needed.

```sh
blood pkg fetch
blood build newtonic_cli.main -o dist/newtonic
python3 -B docs/images/atlas.py lorenz membrane bloch branching
python3 -B docs/images/evidence.py
```

Each animation has a high-resolution PNG for still viewing. The GIFs use
20 frames per second. The simulated clock on each panel shows the physical or
scaled time. Each loop restarts from the indicated initial sample.

| Motion | Still | Data and display |
| --- | --- | --- |
| [Lorenz](lorenz.gif) | [PNG](lorenz.png) | 6,400 consecutive integrations of 0.0125 scaled units from (1, 1, 1). The fixed projection shows the attractor after an initial transient. The trace covers t = 30 through 42. |
| [Membrane](membrane.gif) | [PNG](membrane.png) | Four sine modes (2,3), (4,2), (1,1) and (3,5) start at rest with amplitudes 0.51, 0.38, 0.23 and 0.17 mm. Each frame samples the same initial field at a different time. The coloured mesh and map are two views of the same nodes. |
| [Bloch sphere](bloch.gif) | [PNG](bloch.png) | 81 detunings × 161 time samples. The image shows (1 + z)/2. Dots mark the two rows corresponding to the state vectors. Each computed vector is checked for unit norm within 10⁻⁷. |
| [Reaction network](branching.gif) | [PNG](branching.png) | 126 samples of A → B followed by competing B → C and B → D. The sum of concentrations is checked against 1 mol/m³ within 10⁻⁸. |
| [Orbit convergence](convergence.png) | PNG | Seven runs of the same equal-mass circular orbit. The graph compares position error normalized by radius against the magnitude of the CLI energy drift. |
| [Gravity timing](timing.png) | PNG | Uses the saved [benchmark results](../benchmarks/v0.3.0.txt). Bar lengths represent medians and vertical ticks show p95. |

## Earlier figures

Build the Newtonic CLI from the repository root with `blood pkg fetch` and
`blood build newtonic_cli.main -o dist/newtonic`. Use Python 3 for the figure scripts.
Only the gallery script requires Matplotlib and FFmpeg. Run it with FFmpeg on PATH.

```sh
python3 -B docs/images/make.py
python3 -B docs/images/gallery.py
```

The gallery uses the CLI's plan interface to sample up to 64 points per request.
GIF playback is illustrative. The horizontal axis gives simulated time in seconds.

| Output | Tool | How to read it |
| --- | --- | --- |
| [Driven quantum states](rabi.gif) | `rabi_motion` | The excited fraction is (1 + z)/2. Detuning by the drive rate limits it to 0.5. |
| [Intermediate and product](cascade.gif) | `reaction_cascade` | The intermediate peaks at one second. The competing branch consumes a quarter of its outflow. |
| [Circuit resonance](resonance.svg) | `series_impedance` | At fixed RMS voltage, doubling resistance halves the peak power. |
| [Acid speciation](speciation.svg) | `diprotic_speciation` | The two charged fractions cross at pH 8. The neutral form accounts for the omitted fraction. |

The original light and dark SVGs come from `make.py`. Their animation timing is also
scaled for viewing. The banner contains a decorative orbit.

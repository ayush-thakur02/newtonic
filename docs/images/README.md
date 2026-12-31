# Reproduce the gallery

Build the pinned Newtonic CLI from the repository root with `blood pkg fetch` and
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

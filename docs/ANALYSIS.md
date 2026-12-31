# Response analysis

Choose a model prefix and append a method suffix with an underscore. Each combination
is a separate CLI and MCP tool. For example, `absorption_threshold` finds the distance
at which a beam reaches a specified power. All calls use SI units and increasing
`lower` and `upper` coordinates. Use `describe` to see the exact names and a runnable example.

```sh
dist/newtonic describe absorption_threshold
dist/newtonic call absorption_threshold '{"power":1,"coefficient":1,"lower":0,"upper":2,"target":0.5}'
dist/newtonic cite absorption_threshold
```

The response is exp(−x) W. Expect a crossing at ln(2) ≈ 0.693147 m and a residual
near zero. The publication record contains Ridders' method and the Beer paper
under `model_paper`. Consult the [research index](research/README.md) for the scope
of each citation. The same algorithms serve all models.

## Methods

| Suffix | Calculation and interpretation |
| --- | --- |
| `sensitivity` | First and second derivatives at the midpoint, using five equally spaced points with step (upper − lower)/128. Units are response per coordinate and response per coordinate squared. |
| `integral` | Signed Clenshaw–Curtis area on 32 panels. The absolute difference from 16 panels is a convergence diagnostic. Both grids can miss a narrow feature. |
| `interpolation` | Degree-eight polynomial through nine Chebyshev extrema. Choose `fraction` from 0 to 1 along the interval. The residual is the direct response minus the estimate. |
| `threshold` | Ridders' correction with a bisection safeguard. Endpoint values must bracket `target`. Returns one crossing and the response minus target. Check the residual for steep curves. |
| `peak` | Golden-section search with both endpoints included. Restrict the range to a single maximum or a monotone segment. The coordinate may be ambiguous on a plateau. |
| `harmonic` | Goertzel amplitudes of cosine and sine at `bin` cycles per interval (1–31). Uses 64 samples, excluding the upper endpoint, with phase relative to the lower endpoint. |
| `calibration` | Ordinary least squares with model values as predictors and 2–128 `observations` in response units, evenly spaced including endpoints. Offset has response units. Gain is dimensionless. A constant predictor cannot be fitted. |
| `autocorrelation` | Pearson correlation of the overlapping segments separated by `lag` samples (1–62). A constant segment makes correlation undefined. |
| `quartiles` | Type 7 sample quartiles. The grid gives exact order statistics at ranks 17, 33 and 49, counting from one. |
| `moments` | One-pass mean and population standard deviation. Division is by 65. |

The last three rows use 65 equally spaced coordinates including both endpoints.
These statistics describe the model on the chosen grid. They do not estimate experimental
uncertainty. Split intervals around narrow resonances, fast oscillations or turning points
and repeat at a smaller scale. Finite differences amplify cancellation on nearly flat curves.

Run `python3 scripts/check_analysis.py` after building to compare all 250 examples with independent calculations. See [test tolerances](VALIDATION.md#independent-response-checks).

## Response models

| Area | Prefix | Response | Coordinate and domain | Parameters in order |
| --- | --- | --- | --- | --- |
| Motion | `ringdown` | Oscillator displacement from rest (m) | time (s), nonnegative | `x0` (m), `omega` (rad/s), `zeta` |
| Gravity | `kepler` | Elliptic two-body radius (m) | true anomaly (rad), signed, eccentricity < 1 | `semimajor` (m), `eccentricity` |
| Collisions | `hertz` | Elastic sphere contact force (N) | indentation (m), nonnegative | `effective_modulus` (Pa), `effective_radius` (m) |
| Heat and gases | `planck` | Blackbody spectral radiance (W/(sr m^3)) | wavelength (m), positive | `temperature` (K) |
| Waves and light | `polarization` | Fresnel p reflectance | incidence angle (rad), nonnegative, upper < pi/2 | `n1`, `n2` |
| Chemistry | `cascade` | Intermediate fraction in irreversible A to B to C | time (s), nonnegative | `first_rate` (1/s), `second_rate` (1/s) |
| Quantum | `well` | Infinite well ground state probability density (1/m) | position (m), nonnegative, upper <= length | `length` (m) |
| Relativity | `clock` | Static Schwarzschild clock rate relative to infinity | radius (m), positive, lower above horizon | `mass` (kg) |
| Fluids | `shock` | Normal shock stagnation pressure ratio | upstream Mach number, positive, lower >= 1 | `gamma` |
| Linear circuits | `resonator` | Series RLC mean power at fixed RMS voltage (W) | frequency (Hz), positive | `resistance` (ohm), `inductance` (H), `capacitance` (F), `voltage` (V) |
| Linear elasticity | `beam` | Small-deflection cantilever under tip load (m) | position from clamp (m), nonnegative, upper <= length | `force` (N), `length` (m), `rigidity` (N m^2) |
| Acoustics | `sound` | Isotropic far-field RMS pressure (Pa) | radius (m), positive | `density` (kg/m^3), `speed` (m/s), `power` (W) |
| Photon physics | `absorption` | Beer attenuation of transmitted power (W) | distance (m), nonnegative | `power` (W), `coefficient` (1/m) |
| Nonlinear motion | `libration` | Nonlinear pendulum period (s) | amplitude (rad), nonnegative, upper < pi | `length` (m), `gravity` (m/s^2) |
| Quantum dynamics | `rabi` | Coherent excitation from the ground state | time (s), nonnegative | `drive` (rad/s), `detuning` (rad/s) |
| Orbital dynamics | `hill` | Closed Hill orbit radial offset from maximum (m) | time (s), nonnegative | `amplitude` (m), `mean_motion` (rad/s) |
| Heat and mass transport | `memory` | Running Brownian diffusivity (m^2/s) | time (s), nonnegative | `diffusivity` (m^2/s), `relaxation` (s) |
| Chemical equilibria | `monoanion` | Diprotic acid monoanion concentration with pKa inputs (mol/m^3) | pH, signed | `total` (mol/m^3), `first`, `second` |
| Chemical thermodynamics | `mixing` | Regular solution molar Gibbs energy of mixing (J/mol) | mole fraction, positive, upper < 1 | `temperature` (K), `interaction` (J/mol) |
| Reaction dynamics | `dimer` | Reversible dimer small-signal relaxation time (s) | total monomer equivalents (mol/m^3), positive | `association` (m^3/(mol s)), `reverse` (1/s) |
| Surface and electrochemical dynamics | `coverage` | Langmuir surface coverage | pressure (Pa), nonnegative | `affinity` (1/Pa) |
| Molecular spectroscopy | `doppler` | Thermal Gaussian height relative to line centre | frequency offset (Hz), signed | `center` (Hz), `particle` (kg), `temperature` (K) |
| Statistical thermodynamics | `einstein` | Harmonic mode molar heat capacity (J/(mol K)) | temperature (K), positive | `frequency` (Hz) |
| Excited-state dynamics | `forster` | Dipole energy transfer efficiency | separation (m), positive | `radius` (m) |
| Polymer dynamics | `mayo` | Mayo-Lewis instantaneous first monomer fraction | first monomer feed fraction, nonnegative, upper <= 1 | `ratio_a`, `ratio_b` |

The ringdown starts at displacement `x0` with zero velocity. Its `omega` is the
undamped angular frequency and `zeta` is the damping ratio. The Hill model uses
a circular reference orbit. The Hertz law assumes small elastic indentation. The
beam rigidity is EI. The cascade starts entirely in A, and equal rate constants use
the continuous limit kt exp(−kt). The well spans zero to its length. Rabi drive and
detuning are angular frequencies. For the acid, `first` and `second` denote pKa values.
The Förster radius is the separation at 50% efficiency. The Mayo–Lewis ratios describe
instantaneous incorporation at a specified feed composition.

See [validation](VALIDATION.md) for numerical comparisons. A paper on a related
experiment or a more general model may have different assumptions from these curves.

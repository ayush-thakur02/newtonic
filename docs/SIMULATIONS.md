# Simulation domains

Build the CLI from source. Each tool returns the state at the requested elapsed time
or iteration count. Use `dist/newtonic describe TOOL` for the full schema and
`dist/newtonic cite TOOL` for the publication metadata alone. The [bibliography](research/README.md)
links to publisher records. The equations below include simplifying assumptions
specific to these implementations.

The adaptive models use Dormand–Prince steps with relative tolerance 1e-10 and
absolute tolerance 1e-13. The 20,000-step budget counts accepted and rejected steps.
Compare short trajectories or invariants for chaotic systems. Local tolerances cannot
guarantee long-term trajectory agreement. Units are SI unless normalized.

## Atmospheric convection

Follow the three-mode Lorenz convection truncation. The states describe circulation, horizontal temperature contrast and vertical temperature distortion. Time is scaled by thermal diffusion. This low-order system cannot forecast weather.

```sh
dist/newtonic call lorenz_convection '{"x":1.0,"y":1.0,"z":1.0,"sigma":10.0,"rho":28.0,"beta":2.6666666666666665,"time":0.5}'
```

Edward N. Lorenz (1963). [Deterministic Nonperiodic Flow](<https://doi.org/10.1175/1520-0469(1963)020%3C0130:dnf%3E2.0.co;2>). *Journal of the Atmospheric Sciences*, 20, 130-141. DOI `10.1175/1520-0469(1963)020<0130:dnf>2.0.co;2`.

## Continuous chaos

Advance the Rössler spiral flow in dimensionless time. The linear rotation couples to a nonlinear third coordinate through z(x − c). Long trajectories depend sensitively on initial conditions.

```sh
dist/newtonic call rossler_flow '{"x":1.0,"y":1.0,"z":1.0,"a":0.2,"b":0.2,"c":5.7,"time":2.0}'
```

O.E. Rössler (1976). [An equation for continuous chaos](<https://doi.org/10.1016/0375-9601(76)90101-8>). *Physics Letters A*, 57, 397-398. DOI `10.1016/0375-9601(76)90101-8`.

## Nonlinear electronics

Simulate a Chua circuit with a symmetric piecewise-linear resistor. Two capacitor voltages and an inductor current are normalized. The inner and outer conductance slopes change at x = ±1. The inductor is ideal.

```sh
dist/newtonic call chua_scroll '{"x":0.1,"y":0.0,"z":0.0,"alpha":15.6,"beta":28.0,"inner":-1.143,"outer":-0.714,"time":2.0}'
```

L. Chua, M. Komuro, T. Matsumoto (1986). [The double scroll family](<https://doi.org/10.1109/tcs.1986.1085869>). *IEEE Transactions on Circuits and Systems*, 33, 1072-1118. DOI `10.1109/tcs.1986.1085869`.

## Phase synchronization

Evolve a pair of mutually coupled Sakaguchi–Kuramoto rotators. Coupling is per neighbour, without self-interaction. Phases are unwrapped. Coherence is the magnitude of the mean of the two unit phasors.

```sh
dist/newtonic call phase_locking '{"first":0.0,"second":1.0,"omega_a":1.0,"omega_b":1.2,"coupling":2.0,"lag":0.1,"time":3.0}'
```

Hidetsugu Sakaguchi, Yoshiki Kuramoto (1986). [A Soluble Active Rotator Model Showing Phase Transitions via Mutual Entrainment](<https://doi.org/10.1143/ptp.76.576>). *Progress of Theoretical Physics*, 76, 576-581. DOI `10.1143/ptp.76.576`.

## Lattice dynamics

Evolve two equal unit masses coupled by one Toda bond. Free ends and dimensionless displacements give a bond potential exp(−r) + r − 1 for extension r. Equal and opposite forces conserve momentum.

```sh
dist/newtonic call toda_pair '{"left":0.0,"right":0.5,"speed_a":0.0,"speed_b":0.0,"time":1.0}'
```

Morikazu Toda (1967). [Vibration of a Chain with Nonlinear Interaction](<https://doi.org/10.1143/jpsj.22.431>). *Journal of the Physical Society of Japan*, 22, 431-436. DOI `10.1143/jpsj.22.431`.

## Superconductivity

Advance a resistively and capacitively shunted junction under DC bias. Time uses inverse plasma frequency. Voltage is the scaled phase derivative. Bias and sinusoidal supercurrent are in units of critical current.

```sh
dist/newtonic call josephson_phase '{"phase":0.0,"voltage":0.0,"damping":0.2,"bias":1.2,"time":4.0}'
```

W. C. Stewart (1968). [CURRENT-VOLTAGE CHARACTERISTICS OF JOSEPHSON JUNCTIONS](<https://doi.org/10.1063/1.1651991>). *Applied Physics Letters*, 12, 277-280. DOI `10.1063/1.1651991`.

## Laser dynamics

Simulate a pumped single-mode class B laser without spontaneous emission. A uniform single-mode reduction of spiking dynamics. Pump and inversion use threshold units. Time uses photon lifetimes. The ratio is population lifetime divided by photon lifetime. Zero seed stays dark.

```sh
dist/newtonic call laser_transient '{"inversion":1.0,"photons":0.1,"pump":2.0,"lifetime_ratio":10.0,"time":20.0}'
```

C. L. Tang, H. Statz, G. deMars (1963). [Spectral Output and Spiking Behavior of Solid-State Lasers](<https://doi.org/10.1063/1.1702732>). *Journal of Applied Physics*, 34, 2289-2295. DOI `10.1063/1.1702732`.

## Spin dynamics

Evolve a unit macrospin in a constant axial field with Gilbert damping. Positive precession about +z. The half-angle tangent decays exponentially. The exact antiparallel state remains stationary. No anisotropy or thermal noise.

```sh
dist/newtonic call gilbert_precession '{"tilt":1.5,"azimuth":0.0,"omega":1000000.0,"damping":0.1,"time":1e-06}'
```

T.L. Gilbert (2004). [Classics in Magnetics A Phenomenological Theory of Damping in Ferromagnetic Materials](<https://doi.org/10.1109/tmag.2004.836740>). *IEEE Transactions on Magnetics*, 40, 3443-3449. DOI `10.1109/tmag.2004.836740`.

## Discrete dynamical systems

Iterate the dissipative Hénon map and report its local area factor. The simultaneous update is (1 − ax² + y, bx). Area changes by |b| each iteration. Escaping trajectories can overflow.

```sh
dist/newtonic call henon_map '{"x":0.0,"y":0.0,"a":1.4,"b":0.3,"iterations":40}'
```

M. Hénon (1976). [A two-dimensional mapping with a strange attractor](<https://doi.org/10.1007/bf01608556>). *Communications in Mathematical Physics*, 50, 69-77. DOI `10.1007/bf01608556`.

## Hamiltonian chaos

Iterate the Chirikov standard map on the cylinder. Each kick adds K sin(angle) to momentum before the drift. The angle is wrapped to the principal branch after each drift. Energy is the dimensionless free kinetic energy.

```sh
dist/newtonic call kicked_rotor '{"angle":0.5,"momentum":0.0,"kick":1.1,"iterations":50}'
```

Boris V Chirikov (1979). [A universal instability of many-dimensional oscillator systems](<https://doi.org/10.1016/0370-1573(79)90023-1>). *Physics Reports*, 52, 263-379. DOI `10.1016/0370-1573(79)90023-1`.

<div align="center">

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="docs/images/lorenz.png">
  <img src="docs/images/lorenz.gif" alt="Newtonic 0.3.0. The moving point on the Lorenz attractor follows the circulation trace at left." width="100%">
</picture>

[![Release](https://img.shields.io/github/v/release/ayush-thakur02/newtonic-blood)](https://github.com/ayush-thakur02/newtonic-blood/releases/latest)
[![CI](https://github.com/ayush-thakur02/newtonic-blood/actions/workflows/ci.yml/badge.svg)](https://github.com/ayush-thakur02/newtonic-blood/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-257de0)](LICENSE)
[![Written in Blood 0.0.28](https://img.shields.io/badge/Blood-0.0.28-f47230)](https://github.com/anomalyco/blood)
[![MCP server](https://img.shields.io/badge/MCP-463_tools-00b894)](docs/AGENTS_GUIDE.md)

**A physics and chemistry engine you can call from code, a shell or a language model.**

[Quick start](#quick-start) · [For AI agents](#for-ai-agents) · [The 463 tools](#the-463-tools) · [As a library](#as-a-library) · [Validation](#how-far-to-trust-it) · [Speed](#speed) · [Contributing](#contributing)

</div>

Newtonic runs **463 scientific tools across 40 categories**. Start with a single
calculation, pass its output into a multi-step plan, or use the typed Blood library
to control the integration yourself. The same catalog powers the CLI and MCP server.

| I want to… | Start here |
| --- | --- |
| Reproduce a simulation | [15 new models with runnable inputs](docs/SIMULATIONS.md) |
| Estimate a threshold, fit measurements or integrate a response | [250 analyses across 25 models](docs/ANALYSIS.md) |
| Check which paper a calculation uses | [Research index](docs/research/README.md) or `newtonic cite TOOL` |
| Connect a coding agent | [MCP configuration and plan syntax](docs/AGENTS_GUIDE.md) |
| Assess numerical error | [Validation checks](#how-far-to-trust-it) and [measured performance](#speed) |

> [!WARNING]
> Newtonic is experimental and Blood is pre-alpha. Use independent verification for
> consequential decisions. Do not rely on these simulations for safety-critical work.

## What it can do

The header follows a Lorenz trajectory from scaled time 30 to 42. The orange segment
shows recent motion, and the graph tracks circulation as the trajectory switches lobes.
[Inspect the full-size frame](docs/images/lorenz.png) or [run the equations](docs/SIMULATIONS.md#atmospheric-convection).

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="docs/images/membrane.png">
  <img src="docs/images/membrane.gif" alt="A fixed membrane seen as a moving mesh and as a displacement field in millimetres." width="100%">
</picture>

**Four standing waves, one surface.** The mesh and the overhead map show the same
2,401 displacements from `vibrating_membrane`. Red and blue mark opposite directions.
Watch the nearly stationary lines move as the modes slip out of phase. The mesh
magnifies height. Read the colour bar for the physical amplitude. [Still image](docs/images/membrane.png)

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="docs/images/bloch.png">
  <img src="docs/images/bloch.gif" alt="Two Bloch vectors and a synchronized heat map of excitation versus time and frequency offset." width="100%">
</picture>

**Why the detuned drive misses full inversion.** Each vertical slice combines 81
`rabi_motion` calls. On resonance the excited fraction reaches one at 1 s. At a
detuning equal to the drive rate it peaks at one half. The vectors show the corresponding
states on the Bloch sphere. [Run the cycle](examples/plans/rabi_cycle.json) · [Still image](docs/images/bloch.png)

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="docs/images/branching.png">
  <img src="docs/images/branching.gif" alt="A decaying reactant feeds a transient intermediate, then two products in a three-to-one ratio." width="100%">
</picture>

**Follow the material balance.** The reaction `A → B → C or D` starts with
1 mol/m³ of A. B peaks at 1 s when production and depletion balance. C and D
accumulate in a 3:1 ratio. The coloured areas track concentrations computed by
`reaction_cascade`. [Inspect the kinetic checks](docs/VALIDATION.md) · [Still image](docs/images/branching.png)

<details>
<summary>More simulations — gravity, shock waves, optics and quantum tunnelling</summary>


| | |
| --- | --- |
| <img src="docs/images/figure-eight-light.svg" alt="Three equal masses follow the same figure-eight path"> | <img src="docs/images/shock-tube-light.svg" alt="Density in a shock tube, falling in steps from left to right"> |
| <img src="docs/images/coating-light.svg" alt="Bare glass reflects 4.3% of light; with a coating it reflects under 2.6%"> | <img src="docs/images/tunnelling-light.svg" alt="Two thin barriers with a gap let electrons of certain energies through almost completely"> |

</details>

[Reproduce the figures](docs/images/README.md) or browse the [example plans](examples/plans).

## Quick start

### Linux x86-64 binary

The [v0.3.0 release](https://github.com/ayush-thakur02/newtonic-blood/releases/tag/v0.3.0)
includes a CLI and MCP server built on Ubuntu 24.04. Run the following in an empty directory.
The checksum verifies the downloaded archive against the release manifest.

```sh
(
  set -eu
  url=https://github.com/ayush-thakur02/newtonic-blood/releases/download/v0.3.0
  archive=newtonic-0.3.0-linux-x86_64.tar.gz
  curl -fLO "$url/$archive"
  curl -fLO "$url/SHA256SUMS.txt"
  sha256sum -c SHA256SUMS.txt
  tar -xzf "$archive"
  ./newtonic --version
  ./newtonic call carnot '{"hot":500,"cold":300}'
)
```

Expect `newtonic 0.3.0` and `{"efficiency":0.4}`. Use `./newtonic` in place of
`dist/newtonic` in the examples below. The [installation guide](docs/INSTALL.md)
covers local installation, example files and troubleshooting.

For all 12 plans and the machine-readable catalog, download the
[starter kit](https://github.com/ayush-thakur02/newtonic-blood/releases/download/v0.3.0/newtonic-0.3.0-starter.zip)
and open `START.md`. Browse the [plan index](examples/README.md) for expected results.

### Build from source

Use the default branch for current tools. For the exact published code, add
`--branch v0.3.0` to the clone command.

You need [Blood 0.0.28](https://github.com/anomalyco/blood#get-started) and Clang 16 or later.

```sh
git clone --depth 1 https://github.com/ayush-thakur02/newtonic-blood && cd newtonic-blood
blood pkg fetch
blood build newtonic_cli.main -o dist/newtonic
```

How long does a satellite at 7,000 km take to go round?

```sh
dist/newtonic call orbit_elements '{"position":[7000000,0,0],"velocity":[0,7800,1000],"mu":398600441800000}'
```

```json
{"semi_major_axis":7658641.648617258,"eccentricity":0.08599979981256511,"period":6670.196132518864,"periapsis":7000000.0,"apoapsis":8317283.297234517}
```

| Command | What it does |
| --- | --- |
| `newtonic catalog` | Prints every tool with its schemas, as one JSON array |
| `newtonic cite TOOL` | Returns publication metadata as JSON |
| `newtonic describe TOOL` | Prints one tool |
| `newtonic call TOOL JSON` | Runs a tool |
| `newtonic plan FILE` | Runs several tools, feeding results forward |
| `newtonic mcp` | Serves the tools to an MCP client |

## For AI agents

```mermaid
flowchart LR
    A["AI agent"] -->|MCP| S["newtonic mcp"]
    B["Script or shell"] -->|JSON| C["newtonic call"]
    D["Blood program"] -->|typed calls| L
    S --> R["Tool registry<br/>schemas, limits, checks"]
    C --> R
    R --> L["Physics library<br/>no host access"]
    L --> R
```

Point any MCP client at the binary:

```json
{
  "mcpServers": {
    "newtonic": { "command": "/path/to/newtonic", "args": ["mcp"] }
  }
}
```

A wrong call says what to change, so a model can correct itself:

```json
{"error":{"kind":"invalid_input","at":"bodies[1].mass","message":"must be finite and >= 0"}}
```

**Plans** run several tools in one request. `{"$ref": "orbit.period"}` stands for an earlier result, so
the model never has to copy digits:

```mermaid
sequenceDiagram
    participant M as Model
    participant N as Newtonic
    M->>N: run_plan: orbit_elements, then orbit_propagate for one period
    N->>N: orbit_elements gives period = 6670.196...
    N->>N: orbit_propagate with time = orbit.period
    N-->>M: both results
```

Try one with `dist/newtonic plan examples/plans/orbit_period.json`. The
[agent guide](docs/AGENTS_GUIDE.md) covers errors, limits, exit codes and plans.

### Try a complete calculation

Run `dist/newtonic plan examples/plans/resonance.json` to find a circuit’s resonant frequency
and check its power at two frequencies. With a 10 V RMS source and a 10 Ω resistor, the load
dissipates 10 W at 159.15 Hz and 5 W at the upper band edge of 167.31 Hz.

| Plan | What the next tool receives |
| --- | --- |
| [Resonance](examples/plans/resonance.json) | The center and upper half-power frequencies for a series circuit |
| [Sound level](examples/plans/sound_level.json) | The predicted pressure 10 m from a source, converted to decibels |
| [Filtered beam](examples/plans/filtered_beam.json) | Transmitted power for a photon count, then photon energy for a stopping voltage |

### Simulate a system over time

Run `dist/newtonic plan examples/plans/rabi_cycle.json` to follow a resonantly driven two-level
system. Its population difference starts at −1, reaches +1 after one second and returns to −1
after two seconds. The [four snapshots](examples/plans/rabi_cycle.json) start from the same
initial state. The [heat exchange plan](examples/plans/heat_exchange.json) instead passes the
two final temperatures into a second solve and compares it with one uninterrupted run.

The time evolution tools from nonlinear motion through heat and mass transport return the state at the requested time and a `steps` count.
See the [simulation guide](docs/AGENTS_GUIDE.md#time-domain-simulations) for limits and examples.

### Explore physical chemistry

Run `dist/newtonic plan examples/plans/chemical_decay.json` to compute a rate at 300 K and
compare two samples after one initial half-life. The isothermal sample retains 50% of its
reactant. Heating at 5 K/s leaves about 37.7% in this model.

The [decay plan](examples/plans/chemical_decay.json) passes a rate and half-life to two
simulations. The [redox plan](examples/plans/redox_balance.json) checks that the cell voltage
vanishes at equilibrium. Read the [chemistry conventions](docs/AGENTS_GUIDE.md#chemistry-conventions)
before combining tools. In particular, 1 mol/L is 1,000 mol/m³.

### Connect molecular models

Run `dist/newtonic plan examples/plans/bond_spectrum.json` to turn a bond stiffness and
reduced mass into a vibrational frequency. At 300 K with a 532 nm laser, the example
predicts a Stokes line at 563.85 nm and an anti-Stokes line at 503.56 nm.

- [Bond spectrum](examples/plans/bond_spectrum.json) passes the same frequency to a thermal
  ensemble and a Raman calculation. The [molecular guide](docs/AGENTS_GUIDE.md#molecular-model-conventions)
  explains how to compare their predictions.
- [Polymer aging](examples/plans/polymer_aging.json) passes the mean length of growing chains
  into a random scission simulation. After one bond half-life, the mean length drops from
  7.32 to 1.76 repeat units while the number of fragments increases.

## Research papers

Retrieve just the authors, title, journal, publication
details and DOI. The command works offline. Open the DOI link for the publisher's record.
Browse the [tool-by-tool bibliography](docs/research/README.md) or download
[the JSON index](docs/research/sources.json). Each entry distinguishes model, method and
related research. See [validation](docs/VALIDATION.md) for the checks performed on the code.

For an MCP client, call `cite` with `{"tool":"rabi_motion"}`. For a terminal, run
`dist/newtonic cite rabi_motion`. Both return the same JSON without a simulation.

The published v0.3.0 binary has 403 citation records; the current source catalog has 463. Research
papers can serve multiple tools. For response analyses the record distinguishes the numerical method
from the paired domain publication. Publisher access terms vary.

## The 463 tools

The catalog spans 40 categories with 198 base tools, 15 [additional simulations](docs/SIMULATIONS.md) and 250 [response analyses](docs/ANALYSIS.md).
Combine any prefix below with one of ten suffixes, separated by an underscore.
For example, `well_integral` integrates the ground-state probability density over a
chosen part of a box, and `coverage_threshold` finds the pressure for a chosen coverage.

`sensitivity` · `integral` · `interpolation` · `threshold` · `peak` · `harmonic` ·
`calibration` · `autocorrelation` · `quartiles` · `moments`

```sh
dist/newtonic call coverage_threshold '{"affinity":1,"lower":0,"upper":3,"target":0.5}'
dist/newtonic cite coverage_threshold
dist/newtonic plan examples/plans/half_power.json
```

Expect half coverage at 1 Pa. The citation includes the numerical method and the
underlying study under `model_paper`.
The [half-power plan](examples/plans/half_power.json) passes a calculated distance to the optical model so you can verify the transmitted power is 0.5 W.

| Area | Calculation tools | Analysis prefix |
| --- | --- | --- |
| Motion | `projectile` `projectile_drag` `damped_oscillator` `pendulum_period` `free_rotation` `charged_particle` `cyclotron`<br>`linear_kinematics` `relative_motion` `stopping_distance` `projectile_state` `horizontal_projectile` `free_fall`<br>`angular_kinematics` `circular_motion` `centripetal_force` `rotational_energy` `angular_acceleration` `parallel_axis` `rolling_motion` `gyroscopic_precession`<br>`spring_state` `spring_frequency` `harmonic_state` `pendulum_energy` `physical_pendulum_period` `torsion_pendulum_period`<br>`impulse` `momentum_balance` `center_of_mass` `reduced_mass` `restitution_coefficient` `collision_energy`<br>`circular_orbit_speed` `escape_speed` `vis_viva_speed` `orbital_angular_momentum` | `ringdown` |
| Gravity | `orbit_elements` `orbit_propagate` `nbody` `orbit_transfer`<br>`gravitational_force` `gravitational_field` `gravitational_potential` `gravitational_potential_energy` `gravitational_parameter`<br>`surface_gravity` `mass_from_surface_gravity` `radius_from_surface_gravity` `mean_density` `mass_from_density_radius`<br>`uniform_sphere_field` `spherical_shell_field` `uniform_sphere_binding_energy` `uniform_sphere_central_pressure`<br>`tidal_acceleration` `tidal_force` `hill_radius` `laplace_sphere_of_influence` `fluid_roche_limit` `roche_critical_density`<br>`free_fall_collapse_time` `jeans_length` `jeans_mass` `kepler_period` `semimajor_axis_from_period`<br>`orbit_apsides` `elements_from_apsides` `kepler_equation` `true_anomaly` `orbital_radius` | `kepler` |
| Collisions | `sphere_impact_time` `simulate_balls` `simulate_solids` `normal_impact` | `hertz` |
| Heat and gases | `ideal_gas` `van_der_waals` `carnot` `entropy_change` `thermal_radiation` `planck_radiance` `molecular_speeds` `heat_rod` `blackbody_peak` | `planck` |
| Waves and light | `vibrating_string` `vibrating_membrane` `film_reflection` `lens_image` `quarter_wave` | `polarization` |
| Chemistry | `reaction_kinetics` `intermediate_peak` | `cascade` |
| Quantum | `bound_states` `tunnelling` `box_transition` | `well` |
| Relativity | `space_voyage` `periapsis_advance` `light_deflection` `gravitational_redshift` | `clock` |
| Fluids | `shock_tube` `normal_shock` `pipe_flow` `shock_inversion` | `shock` |
| Linear circuits | `rc_step` `rl_step` `series_resonance` `series_impedance` `loaded_divider` `resonance_design` | `resonator` |
| Linear elasticity | `axial_bar` `cantilever_tip` `column_buckling` `shaft_twist` `elastic_speeds` `elastic_inversion` | `beam` |
| Acoustics | `plane_sound` `sound_interface` `sound_doppler` `helmholtz_resonator` `spherical_sound` `cavity_design` | `sound` |
| Photon physics | `photon_beam` `photoelectric_effect` `compton_scattering` `radiation_pressure` `optical_attenuation` `compton_edge` | `absorption` |
| Nonlinear motion | `duffing_motion` `van_der_pol` `parametric_motion` `pendulum_motion` `coupled_springs` `pendulum_shift` | `libration` |
| Quantum dynamics | `rabi_motion` `bloch_decay` `avoided_crossing` `cavity_exchange` `lambda_transfer` `landau_zener` | `rabi` |
| Orbital dynamics | `hill_motion` `tidal_libration` `orbital_drag` `oblate_orbit` `pulsar_spin` `hill_closure` | `hill` |
| Heat and mass transport | `thermal_exchange` `radiative_cooling` `thermal_wave` `tracer_mode` `brownian_spread` `velocity_memory` | `memory` |
| Chemical equilibria | `acid_balance` `diprotic_speciation` `pair_association` `salt_precipitation` `binary_flash` `diprotic_buffer` | `monoanion` |
| Chemical thermodynamics | `reaction_free_energy` `transition_rate` `regular_solution` `vapor_curve` `redox_potential` `van_t_hoff` | `mixing` |
| Reaction dynamics | `reversible_dimer` `reaction_cascade` `temperature_ramp` `mixed_reactor` `photoisomerization` `dimer_relaxation` | `dimer` |
| Surface and electrochemical dynamics | `competitive_adsorption` `dissociative_uptake` `surface_turnover` `film_transfer` `electrode_step` `langmuir_loading` | `coverage` |
| Molecular spectroscopy | `bond_vibration` `rotor_line` `morse_line` `raman_pair` `doppler_profile` `morse_fit` | `doppler` |
| Statistical thermodynamics | `vibrational_ensemble` `conformer_population` `translation_entropy` `rotational_ensemble` `isotope_exchange` `mode_entropy` | `einstein` |
| Excited-state dynamics | `fluorescence_quench` `resonance_transfer` `intersystem_crossing` `exciton_annihilation` `optical_shelving` `transfer_distance` | `forster` |
| Polymer dynamics | `step_growth` `living_growth` `chain_scission` `copolymer_drift` `polymer_relaxation` `copolymer_azeotrope` | `mayo` |

### Additional simulation categories

Try `dist/newtonic plan examples/plans/rotor_restart.json` to compare a split trajectory with a single run. The `restart` and `whole` states should match.

| Category | Simulation | Scope |
| --- | --- | --- |
| Atmospheric convection | [`lorenz_convection`](docs/SIMULATIONS.md#atmospheric-convection) | Follow the three-mode Lorenz convection truncation. |
| Continuous chaos | [`rossler_flow`](docs/SIMULATIONS.md#continuous-chaos) | Advance the Rössler spiral flow in dimensionless time. |
| Nonlinear electronics | [`chua_scroll`](docs/SIMULATIONS.md#nonlinear-electronics) | Simulate a Chua circuit with a symmetric piecewise-linear resistor. |
| Phase synchronization | [`phase_locking`](docs/SIMULATIONS.md#phase-synchronization) | Evolve a pair of mutually coupled Sakaguchi–Kuramoto rotators. |
| Lattice dynamics | [`toda_pair`](docs/SIMULATIONS.md#lattice-dynamics) | Evolve two equal unit masses coupled by one Toda bond. |
| Superconductivity | [`josephson_phase`](docs/SIMULATIONS.md#superconductivity) | Advance a resistively and capacitively shunted junction under DC bias. |
| Laser dynamics | [`laser_transient`](docs/SIMULATIONS.md#laser-dynamics) | Simulate a pumped single-mode class B laser without spontaneous emission. |
| Spin dynamics | [`gilbert_precession`](docs/SIMULATIONS.md#spin-dynamics) | Evolve a unit macrospin in a constant axial field with Gilbert damping. |
| Discrete dynamical systems | [`henon_map`](docs/SIMULATIONS.md#discrete-dynamical-systems) | Iterate the dissipative Hénon map and report its local area factor. |
| Hamiltonian chaos | [`kicked_rotor`](docs/SIMULATIONS.md#hamiltonian-chaos) | Iterate the Chirikov standard map on the cylinder. |
| Gravitational radiation | [`binary_inspiral`](docs/SIMULATIONS.md#gravitational-radiation) | Track quadrupole orbital decay of a circular point-mass binary. |
| Cosmology | [`dust_expansion`](docs/SIMULATIONS.md#cosmology) | Propagate a flat pressureless Einstein–de Sitter universe. |
| Crystallization | [`avrami_growth`](docs/SIMULATIONS.md#crystallization) | Track isothermal phase conversion by Avrami kinetics. |
| Rheology | [`maxwell_loading`](docs/SIMULATIONS.md#rheology) | Advance a Maxwell element at a constant imposed shear rate. |
| Catchment hydrology | [`horton_infiltration`](docs/SIMULATIONS.md#catchment-hydrology) | Accumulate infiltration under continuously ponded conditions. |

## As a library

The library does more than the tools expose.

| Module | Physics |
| --- | --- |
| `newtonic.ode` | RK4, adaptive Dormand-Prince 5(4), and Radau IIA for stiff systems |
| `newtonic.mechanics` | Projectiles with drag, damped oscillators, pendulums at any amplitude |
| `newtonic.gravity` | N-body simulation (Verlet, fourth-order Yoshida, optional Barnes-Hut tree), exact two-body orbits |
| `newtonic.rigid` | Rigid-body rotation and motion |
| `newtonic.charged` | Charged particles in electric and magnetic fields (Boris method) |
| `newtonic.contact` | Sphere, plane and box contacts, time of impact, broad phase |
| `newtonic.world` | Balls with bounce, friction, spin and exactly timed impacts |
| `newtonic.shapes` | Contacts between boxes, capsules, balls and planes |
| `newtonic.solids` | Boxes, capsules and balls with friction, stacking, pins, hinges and rods |
| `newtonic.thermo` | Gas laws, entropy, Carnot limit, black-body radiation, molecular speeds, heat conduction |
| `newtonic.waves` | Waves on strings and rectangular membranes |
| `newtonic.kinetics` | Chemical reactions under the law of mass action |
| `newtonic.optics` | Refraction, thin films, lenses and gratings |
| `newtonic.quantum` | Bound states, tunnelling and wave packets in one dimension |
| `newtonic.relativity` | Boosts, relativistic motion, orbits and light near a mass |
| `newtonic.fluids` | Shock tubes, one-dimensional gas dynamics, normal shocks, pipe flow |
| `newtonic.domains` | Adaptive flows, iterated maps and closed-form evolution across 15 domains |
| `newtonic.agent` | The tool registry, argument checking and plans |

Add it to `package.blood`. Your package also needs a direct dependency on `math` if it builds vectors
itself.

```blood
deps: [
    Dep { name: "newtonic", source: .Git { url: "https://github.com/ayush-thakur02/newtonic-blood", branch: "main", path: "newtonic" }, caps: [] }
    Dep { name: "math", source: .Blood, caps: [] }
]
```

```blood
let start = newtonic.gravity.State { pos: math.DVec3.new(7.0e6, 0.0, 0.0), vel: math.DVec3.new(0.0, 7800.0, 1000.0) }
let later = newtonic.gravity.propagate(start, 3.986_004_418e14, 3600.0)?
```

`package.lock` pins the exact commit. [`examples/orbit`](examples/orbit/main.blood) solves one problem
three ways and compares the answers.

## How it fits together

Browse [physics](newtonic/physics), [chemistry](newtonic/chemistry),
[numerical solvers](newtonic/numerics) and [shared code](newtonic/core).
The [source map](docs/ARCHITECTURE.md) pairs each module with its subject.
Tests live next to the implementations they check.

```mermaid
flowchart TB
    subgraph apps["Applications: may use stdio and files"]
        CLI["newtonic_cli<br/>command line and MCP server"]
    end
    subgraph core["newtonic: no capabilities"]
        AG["agent<br/>registry, checks, plans"]
        subgraph physics["Physics"]
            ME["mechanics, gravity,<br/>rigid, charged"]
            CO["contact, world,<br/>shapes, solids"]
            MA["thermo, kinetics,<br/>fluids"]
            WA["waves, optics,<br/>quantum, relativity"]
        end
        ODE["ode: RK4, Dormand-Prince, Radau"]
    end
    CLI --> AG --> physics --> ODE
```

[ARCHITECTURE.md](docs/ARCHITECTURE.md) explains the decisions behind it.

## How far to trust it

**Check the quantity you care about.** A conserved total can hide a wrong position
or phase. In this circular two-body experiment, 64 steps brought energy drift down to
4.44 × 10⁻¹⁶, yet the first body missed its starting point by 0.054% of the orbital
radius. At 128 steps that distance fell to 0.00338%.

![Position error falls by roughly a factor of sixteen per step halving, while energy drift levels off near rounding precision.](docs/images/convergence.png)

The example uses equal masses of 0.5 at x = ±0.5, tangential velocities ±0.5,
G = 1 and a period of 2π. The CLI's fourth-order `nbody` integrator advances the
same period at seven resolutions. [Reproduce the calculation](docs/images/evidence.py).

### What the tests establish

The v0.3.0 suite passed **434 tests**. The table gives acceptance criteria for
specific cases. It does not assign an accuracy rating to an entire model.

| Test case | Reference and criterion | What can still go wrong |
| --- | --- | --- |
| Three-body orbit | Figure-eight closure within 10⁻⁶ | Unresolved close encounters can shift the orbit. |
| Gravity tree | Under 1% RMS force error on eight seeded 2,000-body clusters at opening angle 0.5 | Individual bodies can have larger errors. Tree forces do not conserve momentum exactly. |
| Thermal radiation | Integrated Planck spectrum agrees with σT⁴ within 10⁻⁹ | A real surface can have wavelength-dependent emissivity. |
| Relativistic orbit | Mercury’s 42.98 arcseconds per century within 0.1% | The model omits perturbations from other planets. |
| Reaction cascade | Repeated-rate limit and branch selectivity within 10⁻⁷ or exact | The result depends on the chosen reaction network and rate constants. |
| Binary inspiral | Separation and frequency ratios within 10⁻¹³ for circular decay | The weak-field approximation breaks down near merger. |

### Before relying on a result

1. **Inspect inputs.** Run `newtonic describe TOOL`. Check units, signs and whether time
   is physical or scaled. Use `cite` to inspect the assumptions behind the model.
2. **Repeat at higher resolution.** For fixed steps, halve `dt` and double `steps`.
   For sampled analyses, split the interval around peaks. Both integration grids
   can miss a narrow feature. Check a threshold by feeding it into the forward model.
3. **Test an invariant or limiting case.** Check mass balance, a norm or an exact
   solution as well as the observable. For chaotic flows, compare short segments
   and statistics. Long trajectories can separate even with tight tolerances.
4. **Treat failures as data.** Inspect the error path and work limit. A finite result
   can still be outside the model’s domain of practical validity. Repeated calls on
   one build are deterministic. Different architectures can round differently.

[Validation matrix and known limits](docs/VALIDATION.md) · [Independent checks for 250 examples](scripts/check_analysis.py) · [Worked inverse and forward check](examples/plans/half_power.json)

## Speed

**At 2,000 bodies, the tree took 3.07 ms per step against 9.86 ms for direct
summation** on this machine. That is a 3.2× speedup for the measured distribution.
Both runs use the library's Verlet integrator. The tree trades exact pairwise
forces for an approximation. The CLI `nbody` tool uses a fourth-order method and
limits input to 500 bodies, so the large runs below require the library.

![Median and 95th-percentile step times comparing direct and tree gravity at 1,000 and 2,000 bodies.](docs/images/timing.png)

### Library benchmarks

One run of `blood bench` with Blood 0.0.28 at `-O3` on a Debian 13 x86-64 guest
reporting an AMD EPYC 9V74 CPU. Each row measures a single operation in a
compiled benchmark loop. The median is the typical measured cost. The p95 column
shows the slower end of the run. Host load, compiler and input geometry affect both.

| Operation | Median | p95 |
| --- | ---: | ---: |
| Direct gravity, 100 bodies | 25.44 µs | 28.48 µs |
| Direct gravity, 1,000 bodies | 2.481 ms | 2.701 ms |
| Direct gravity, 2,000 bodies | 9.857 ms | 13.125 ms |
| Barnes–Hut, 1,000 bodies | 1.127 ms | 1.182 ms |
| Barnes–Hut, 2,000 bodies | 3.072 ms | 3.436 ms |
| Barnes–Hut, 10,000 bodies | 26.790 ms | 28.259 ms |
| Broad-phase search, 1,000 bounding boxes | 1.015 ms | 1.100 ms |
| 100 balls resting on a floor | 0.645 ms | 1.035 ms |
| Stack of ten boxes | 96.34 µs | 100.11 µs |
| Rigid-body rotation | 327 ns | 549 ns |
| Kepler propagation | 292 ns | 334 ns |

### Command-line cost

A fresh process computing one `rabi_motion` state took **1.11 ms median** and
1.79 ms p95. A single plan with 32 states took **5.60 ms median** and 6.53 ms
p95, about 0.175 ms per state at the median. Batch related work in a plan to
share startup cost. These measurements include process launch, JSON transport and
exit. They exclude the caller’s result parsing and any model or network latency.

[Benchmark inputs and reproduction](docs/benchmarks/README.md) · [Raw library output](docs/benchmarks/v0.3.0.txt) · [CLI timings](docs/benchmarks/cli-v0.3.0.txt)

## Contributing

Bug reports, corrections and new physics are welcome. Fork the repository, make a branch and open a pull
request. The maintainer reviews and merges every change. [CONTRIBUTING.md](CONTRIBUTING.md) explains
the one firm rule: compare every result with something other than itself.

Good places to start are the [open issues](https://github.com/ayush-thakur02/newtonic-blood/issues) and the
[roadmap](docs/ROADMAP.md).

## License

[MIT](LICENSE). See [THIRD-PARTY.md](THIRD-PARTY.md) for what the binary includes.

# Changelog

Versions follow [Semantic Versioning](https://semver.org). Before 1.0, minor versions may break APIs.

## Unreleased

- Added 30 Motion tools for kinematics, rigid-body rotation, oscillators, collisions and orbital state
  calculations.
- Added 30 Gravity tools for Newtonian fields, bulk properties, tidal and Roche scales, collapse,
  Jeans instability and elliptic-orbit relations.
- Added independent formula, conservation and invalid-domain checks, with a DOI-backed source record
  for every new tool.
- Organized the Motion and Gravity registries, implementations and tests under
  `newtonic/agent/motion/` and `newtonic/agent/gravity/`.

## 0.3.0 — 2026-12-31

Newtonic now includes 403 tools across 40 categories, up from 113 tools in v0.2.0.
The Linux CLI and MCP server share the same offline research index.

- Added 25 scientific calculations and 250 response analyses across 25 models.
- Added 15 simulation domains including Lorenz convection, Josephson junctions,
  spin precession, gravitational radiation, crystallization and infiltration.
- Added `cite` for publication metadata, DOI links and paired numerical and model references.
- Added two worked plans for optical inversion and rotor restart. The starter kit
  includes all 12 plans, the machine-readable catalog, bibliography and guides.
- Added four animated scientific figures with stills, an orbital convergence
  experiment, and separate timings for numerical kernels and CLI processes.
- Organized the source by subject and retained the existing 113 tool names.

## 0.2.0 — 2026-12-31

First public GitHub release. Newtonic includes 113 physics and chemistry tools, an MCP
stdio server, a typed Blood library and runnable JSON plans. The Linux x86-64 archive
includes the CLI and license notices. The source distribution includes the examples.

### Highlights

- Added runnable bond spectroscopy and polymer aging plans with cross-model tests.
- `newtonic.polymers` adds Blood functions and agent tools for polymer dynamics.
- `newtonic.photophysics` adds Blood functions and agent tools for excited-state dynamics.
- `newtonic.ensembles` adds Blood functions and agent tools for statistical thermodynamics.
- `newtonic.spectroscopy` adds Blood functions and agent tools for molecular spectroscopy.
- `newtonic.interfaces` adds Blood functions and agent tools for surface and electrochemical dynamics.
- `newtonic.reaction_dynamics` adds Blood functions and agent tools for reaction dynamics.
- `newtonic.thermochemistry` adds Blood functions and agent tools for chemical thermodynamics.
- `newtonic.equilibria` adds Blood functions and agent tools for chemical equilibria.

- The 20 new time-domain tools report adaptive step counts and share the plan work limit.
  Added example plans for a Rabi cycle and a restarted thermal simulation.
- `newtonic.transport` adds Blood functions and agent tools for heat and mass transport.
- `newtonic.astrodynamics` adds Blood functions and agent tools for orbital dynamics.
- `newtonic.coherence` adds Blood functions and agent tools for quantum dynamics.
- `newtonic.nonlinear` adds Blood functions and agent tools for nonlinear motion.
- `newtonic.photonics` adds Blood functions and agent tools for photon physics.
- `newtonic.acoustics` adds Blood functions and agent tools for acoustics.
- `newtonic.elasticity` adds Blood functions and agent tools for linear elasticity.
- `newtonic.circuits` adds Blood functions and agent tools for linear circuits.

- Mechanics and relativity now handle vertical launches, extreme pendulum periods, weak thrust
  and near-horizon clock rates more accurately. Overflow errors identify the affected output.
- Thermodynamics preserves finite pressure, entropy, molecular speeds and spectral radiance
  when intermediate products or ratios exceed floating-point range.
- Wave grids validate edited dimensions before planning steps. Stencils and stability estimates
  handle extreme scales, and zero-step rigid solid runs leave joint velocities unchanged.
- Optics handles extreme index scales at bare interfaces, rejects unrepresentable ray matrix
  coefficients and ignores slit spacing in single-slit diffraction.

- The project is now called Newtonic. It was Ichor: the package, its namespaces, the command and the
  repository are all renamed.
- `newtonic.charged`: charged particles in electric and magnetic fields, and the `charged_particle` tool.
- `newtonic.world`: fast impacts are timed exactly, so balls no longer pass through each other at long
  steps. `World.max_impacts` bounds the work.
- `newtonic.gravity`: `System.set_opening_angle` switches large systems to a Barnes-Hut tree, and
  `System.acceleration` reads one body's acceleration.
- `newtonic.waves`: strings and rectangular membranes, and the `vibrating_string` and
  `vibrating_membrane` tools.
- `newtonic.ode.radau5`: an implicit fifth-order solver for stiff systems.
- `newtonic.shapes`: contacts between boxes, capsules, balls and planes.
- `newtonic.solids`: rigid bodies of those shapes with friction, stacking, pins, hinges and rods, and the
  `simulate_solids` tool.
- `newtonic.kinetics`: mass-action chemical reactions, and the `reaction_kinetics` tool.
- `newtonic.optics`: refraction, reflection, thin-film stacks, lenses and gratings, and the
  `film_reflection` and `lens_image` tools. `newtonic.Complex` holds complex numbers.
- `newtonic.quantum`: bound states, tunnelling and wave packets in one dimension, and the `bound_states`
  and `tunnelling` tools.
- `newtonic.relativity`: boosts, velocity addition, steady acceleration, clocks, orbits and light around a
  mass, and the `space_voyage`, `periapsis_advance` and `light_deflection` tools.
- `newtonic.fluids`: the exact Riemann problem, one-dimensional gas dynamics, normal shocks and pipe flow,
  and the `shock_tube`, `normal_shock` and `pipe_flow` tools.
- `newtonic.quantum`: `Well.states` keeps nearly equal levels apart.
- Tools: list and step limits are in the schemas; plans have copy and work limits; errors name the
  argument as the tool calls it; whole numbers may be written `1000.0`; `free_rotation` reports
  `energy_drift`; fixed solids stay fixed when their state is given back.
- `newtonic.agent.Args`: limits moved from the accessors to `Param.up_to`.

Fixed in modules that 0.1.0 already had:

- `gravity.propagate` was wrong for orbits within about 1e-8 of a parabola.
- `gravity.System.run` used old forces for its first step after a public field was edited.
- `contact.time_of_impact` lost accuracy beyond 1e8 radii and overflowed at extreme speeds.
- `world`: a single long step could carry a slowly moving ball through a floor.
- `projectile_drag` never returned for flights shorter than 1e-300 s.

## 0.1.0

Initial source version before GitHub releases.
- `newtonic.ode`: fixed-step RK4 and adaptive Dormand-Prince 5(4).
- `newtonic.mechanics`: projectiles with and without drag, damped oscillators, exact pendulum period.
- `newtonic.gravity`: N-body systems with Verlet and Yoshida integrators, exact two-body orbits.
- `newtonic.rigid`: rigid-body motion with a symplectic splitting.
- `newtonic.contact` and `newtonic.world`: collision tests, a broad phase, and balls with bounce, friction
  and spin.
- `newtonic.thermo`: gas laws, entropy, radiation, molecular speeds and heat conduction.
- `newtonic.agent`: 18 self-describing tools with generated JSON Schemas, and plans that chain them.
- `newtonic`: a command line and an MCP server over the same tools.

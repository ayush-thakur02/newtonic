# Validation

What each module is compared with. Every row is a test that runs in CI.

| Module | Compared with | Bound in the test |
| --- | --- | --- |
| Response curves | Cantilever cubic derivatives, integral and interpolation, shifted Hill cosine and ideal copolymer statistics | 1e-12 absolute or tighter |
| Crossing and peak | Beer half-power distance and equal-rate cascade maximum | 1e-13 on crossing, 1e-7 on peak coordinate |
| `constants` | σ and Wien's constant recomputed from the exact SI constants | 1e-13 relative |
| `ode.rk4` | `exp(-t)`; exact quadrature of a cubic | order 3.9 to 4.1; 1e-14 |
| `ode.dopri5` | Ten oscillator periods; `exp(sin t)` | 1e-7; work grows as tolerance^(-1/5) |
| `ode.radau5` | Exact stability function of one step; Robertson's problem at t = 1e11 against the [IVP test set](https://archimede.uniba.it/~testset/src/problems/rober.f) | 1e-13; 1e-9 |
| `ode.radau5` stiffness | Prothero-Robinson with a decay rate of 1e6; `dopri5` on a van der Pol oscillator | 1e-7 |
| `mechanics.projectile_drag` | Closed form for vertical flight with quadratic drag | 1e-9 |
| `mechanics.damped_oscillator` | `dopri5` in all three regimes | 1e-9 |
| `mechanics.pendulum_period` | K(sin 45°) from Γ(1/4); `dopri5` at 2.5 rad | 1e-14; 1e-9 |
| `gravity` integrators | The exact Kepler orbit | order 1.9 to 2.1 and 3.8 to 4.2 |
| `gravity` conservation | Momentum, angular momentum and energy over 100 orbits | 1e-13, 1e-13, 2e-5 |
| `gravity` three bodies | The figure-eight orbit closes (Chenciner and Montgomery, 2000) | 1e-6 |
| `gravity` tree | Direct summation over 2,000-body Plummer clusters, 8 seeds, opening angle 0.5 | 1% RMS |
| `gravity.propagate` | `dopri5` on inclined orbits; vis-viva on 400,000 orbits up to e = 1 - 1e-8; Barker's equation for a parabola | 1e-8; 1e-7 / r; 2e-6 |
| `rigid` | Euler's equations by `dopri5`; symmetric-top precession | order 1.95 to 2.05; 1e-6 |
| `rigid` conservation | Angular momentum through middle-axis flips | 1e-11 |
| `charged` | Gyroradius m v / (q B); the crossed-field cycloid; `dopri5` in varying fields | 1e-5; order 1.95 to 2.05; 1e-7 |
| `charged` conservation | Speed in a magnetic field, at any step size | 1e-12 |
| `contact` | Brute force for the broad phase; distance at the time of impact | equal; 1e-12 |
| `world` impacts | One-dimensional impact formula; right-angle elastic scattering | 1e-12 |
| `world` friction | A sliding ball ends up rolling at 5/7 of its speed | 1e-9 |
| `world` bounce | Rebound height e²h at `dt` = 1e-4; a fast bounce at `dt` = 0.15 | 2e-3; 1e-7 |
| `world` fast impacts | Closed-form impulse at 100 radii per step; a line of balls; a gas at 10 radii per step | 1e-6; 1e-9; no overlaps |
| `shapes` | Volumes sampled for overlap; the depth is the shortest way out over random directions; capsule inertia summed by slices | 1% of the thickness; 1e-8 |
| `solids` friction | Sliding at g (sin θ - μ cos θ); tipping at width / height; rolling at g sin θ / (1 + I / m r²) | 0.2% |
| `solids` stacking | Ten boxes at rest after 10 s | 1e-3 m/s |
| `solids` joints | Exact pendulum period at 2 rad; Lagrange's equations for a double pendulum of boxes | 0.1%, order above 1.9; 1e-4 m |
| `thermo` van der Waals | CO₂ critical point as measured; flatness at the critical point | 0.2% and 0.5%; 1e-8 |
| `thermo` radiation | Planck's law integrated to σT⁴ | 1e-9 |
| `thermo` molecular speeds | Moments of the Maxwell-Boltzmann density | 1e-9 |
| `thermo.Rod` | Decay of a sine mode; heat kept by an insulated rod | order 1.95 to 2.05; 1e-11 |
| `waves` strings | d'Alembert: any shape returns inverted after one crossing and restored after two | 1e-12 |
| `waves` standing modes | Closed form in one and two dimensions | order 1.95 to 2.05 |
| `waves` energy | Discrete energy of rough shapes over 20,000 steps; textbook energy of a mode | 1e-12; 1e-5 |
| `kinetics` | Bateman's decay chain; closed form of 2 A → B; an equilibrium constant of 1e6 | 1e-8, 1e-8, 1e-7 |
| `optics` interfaces | Brewster's and critical angles; equal reflection from both sides | 1e-12 |
| `optics` films | Airy's sum for one film; the closed form of a quarter-wave mirror | 1e-12 |
| `optics` lenses and gratings | Lensmaker's equation; waves summed from 10,000 points across the slits | 1e-12; 1e-5 |
| `quantum` levels | Box, and oscillator at (n + 1/2) quanta | 1e-10 on the grid; order 1.98 to 2.02 |
| `quantum` tunnelling | Closed form of one barrier; full passage at a double barrier's resonance; Kronig and Penney's crystal of 5,000 cells | 1e-9; above 0.999; 1e-8 |
| `quantum` packets | Speed and spreading of a free packet; a coherent state swings classically; probability | 0.5%; 0.02 nm of 2; 1e-11 |
| `relativity` motion | Boosts undone and the interval kept; a voyage against its equation of motion | 1e-13; 1e-9 |
| `relativity` orbits | Mercury's 42.98 arcseconds a century; `rk4` on the geodesic of a tight orbit | 0.1%; 1e-7 |
| `relativity` light | Second-order weak-field formula; `rk4` on the geodesic near the photon sphere; 50-digit values 1e-7 above it | 1e-9; 1e-7; 1e-8 |
| `fluids.riemann` | Star states of Toro's five tests; the three shock balances on random jumps; 40,000 jumps up to 95% of the way to a vacuum | five printed digits; 1e-8; 1e-11 |
| `fluids.Tube` | The exact shock tube; a standing sound wave; mass and energy between closed ends | mean 2e-3 at 400 cells; order above 1.8; 1e-12 |
| `fluids` shocks and pipes | NACA Report 1135 at Mach 2; Poiseuille's law; Colebrook's equation put back | 2e-4; 1e-12; 1e-12 |
| `circuits.rc_step` | the half-charge time and the initial slope | 1e-12 or exact |
| `circuits.rl_step` | Kirchhoff voltage balance and quarter energy at half current | 1e-12 or exact |
| `circuits.series_resonance` | the half-power reactance condition at both band edges | 1e-12 or exact |
| `circuits.series_impedance` | a purely resistive load at resonance | 1e-12 or exact |
| `circuits.loaded_divider` | power conservation for three equal resistors | 1e-12 or exact |
| `elasticity.axial_bar` | a linear spring of stiffness 1000 N/m in compression | 1e-12 or exact |
| `elasticity.cantilever_tip` | the integral of triangular bending curvature | 1e-12 or exact |
| `elasticity.column_buckling` | the pinned sine mode and the fixed-free quarter load | 1e-12 or exact |
| `elasticity.shaft_twist` | the solid disk moment and removal of a half-radius core | 1e-12 or exact |
| `elasticity.elastic_speeds` | equal Lamé parameters at Poisson ratio one quarter | 1e-12 or exact |
| `acoustics.plane_sound` | a tenfold pressure increase and unit energy flux | 1e-12 or exact |
| `acoustics.sound_interface` | pressure continuity, power conservation and phase reversal | 1e-12 or exact |
| `acoustics.sound_doppler` | co-moving observers and a half-sonic approaching source | 1e-12 or exact |
| `acoustics.helmholtz_resonator` | the mass and spring limit and inverse square root volume scaling | 1e-12 or exact |
| `acoustics.spherical_sound` | integrated source power and halved pressure at twice the radius | 1e-12 or exact |
| `photonics.photon_beam` | one electronvolt photons and the massless energy relation | 1e-12 or exact |
| `photonics.photoelectric_effect` | a two electronvolt work function above and below threshold | 1e-12 or exact |
| `photonics.compton_scattering` | backscatter doubling the Compton wavelength shift and energy conservation | 1e-12 or exact |
| `photonics.radiation_pressure` | one momentum transfer for absorption and two for reflection | 1e-12 or exact |
| `photonics.optical_attenuation` | two half-value layers and the thin-layer limit | 1e-12 or exact |
| `nonlinear.duffing_motion` | conserved quartic energy without drive or drag | 1e-7 or exact |
| `nonlinear.van_der_pol` | the zero-gain harmonic limit | 1e-7 or exact |
| `nonlinear.parametric_motion` | the doubled frequency for a static fourfold stiffness | 1e-7 or exact |
| `nonlinear.pendulum_motion` | energy conservation at large amplitude | 1e-7 or exact |
| `nonlinear.coupled_springs` | symmetric and antisymmetric normal mode superposition | 1e-7 or exact |
| `coherence.rabi_motion` | the detuned transition probability and unit Bloch norm | 1e-7 or exact |
| `coherence.bloch_decay` | undriven exponential population loss | 1e-7 or exact |
| `coherence.avoided_crossing` | unitary evolution across a symmetric sweep | 1e-7 or exact |
| `coherence.cavity_exchange` | equal-loss damped vacuum oscillations | 1e-7 or exact |
| `coherence.lambda_transfer` | complete transfer after a symmetric bright-state cycle | 1e-7 or exact |
| `astrodynamics.hill_motion` | the closed two-to-one relative ellipse | 1e-7 or exact |
| `astrodynamics.tidal_libration` | conserved rotational and tidal energy | 1e-7 or exact |
| `astrodynamics.orbital_drag` | exponential loss of specific angular momentum | 1e-7 or exact |
| `astrodynamics.oblate_orbit` | a circular orbit in the perturbed field | 1e-7 or exact |
| `astrodynamics.pulsar_spin` | the integrated magnetic dipole braking law | 1e-7 or exact |
| `transport.thermal_exchange` | total energy conservation and exponential equilibration | 1e-7 or exact |
| `transport.radiative_cooling` | the linear evolution of inverse cubed temperature in vacuum | 1e-7 or exact |
| `transport.thermal_wave` | the critically damped repeated root | 1e-7 or exact |
| `transport.tracer_mode` | the translated and attenuated Fourier mode | 1e-7 or exact |
| `transport.brownian_spread` | the integral of the exponential velocity autocorrelation | 1e-7 or exact |
| `equilibria.acid_balance` | charge balance and the mass action quotient | 1e-7 or exact |
| `equilibria.diprotic_speciation` | equal endpoint populations at the midpoint of the two pKa values | 1e-7 or exact |
| `equilibria.pair_association` | a unit concentration of complex at the specified totals | 1e-7 or exact |
| `equilibria.salt_precipitation` | saturation and unchanged ion excess | 1e-7 or exact |
| `equilibria.binary_flash` | the symmetric lever rule and vapor normalization | 1e-7 or exact |
| `thermochemistry.reaction_free_energy` | zero free energy at the enthalpy to entropy crossover | 1e-7 or exact |
| `thermochemistry.transition_rate` | the thermal frequency at zero activation free energy | 1e-7 or exact |
| `thermochemistry.regular_solution` | the equimolar critical point | 1e-7 or exact |
| `thermochemistry.vapor_curve` | a pressure doubling over a prescribed reciprocal temperature interval | 1e-7 or exact |
| `thermochemistry.redox_potential` | the one-electron potential shift per decade at 298.15 K | 1e-7 or exact |
| `reaction_dynamics.reversible_dimer` | the irreversible second-order limit and monomer balance | 1e-7 or exact |
| `reaction_dynamics.reaction_cascade` | the repeated rate constant limit and branch selectivity | 1e-7 or exact |
| `reaction_dynamics.temperature_ramp` | the isothermal first-order limit | 1e-7 or exact |
| `reaction_dynamics.mixed_reactor` | the dilution balance and irreversible startup curve | 1e-7 or exact |
| `reaction_dynamics.photoisomerization` | symmetric two-state relaxation | 1e-7 or exact |
| `interfaces.competitive_adsorption` | equal-loss Langmuir relaxation and arrival selectivity | 1e-7 or exact |
| `interfaces.dissociative_uptake` | the irreversible pair-vacancy law | 1e-7 or exact |
| `interfaces.surface_turnover` | integrated transient site occupancy | 1e-7 or exact |
| `interfaces.film_transfer` | the matched transport and reaction timescale solution | 1e-7 or exact |
| `interfaces.electrode_step` | the blocking electrode charging curve | 1e-7 or exact |

## Physical chemistry checks

The equilibrium tests check charge balance, ion products, phase compositions and material
balances. The acid calculation brackets the hydrogen concentration between neutral water
and complete dissociation plus neutral water, then bisects its logarithm 64 times.
A dilution test checks convergence to pH 7 for the specified water ion product.

The trace tests check 1e-20 mol/m³ free solute and a 1e-25 (mol/m³)² solubility product
to 1e-12 relative error. Direct subtraction from the original totals loses these residues.
The kinetic tests include exactly solvable limits. These checks do not establish accuracy
for arbitrary reaction parameters, nonideal solutions or stiff dynamics.
| `spectroscopy.bond_vibration` | a spring with angular frequency 2e14 radians per second | 1e-7 or exact |
| `spectroscopy.rotor_line` | the J equals two angular momentum eigenvalue | 1e-7 or exact |
| `spectroscopy.morse_line` | a well ten harmonic quanta deep | 1e-7 or exact |
| `spectroscopy.raman_pair` | symmetric frequency shifts and a Boltzmann factor of one half | 1e-7 or exact |
| `spectroscopy.doppler_profile` | half height at one half-width for unit frequency variance | 1e-7 or exact |
| `ensembles.vibrational_ensemble` | the geometric distribution with adjacent weight ratio one half | 1e-7 or exact |
| `ensembles.conformer_population` | degeneracy exactly compensating an energy gap | 1e-7 or exact |
| `ensembles.translation_entropy` | a prescribed phase space density of one thousandth | 1e-7 or exact |
| `ensembles.rotational_ensemble` | equal total weights for the first two rotational levels | 1e-7 or exact |
| `ensembles.isotope_exchange` | unit equilibrium constant for equivalent environments | 1e-7 or exact |
| `photophysics.fluorescence_quench` | first-order survival and radiative branching | 1e-7 or exact |
| `photophysics.resonance_transfer` | half transfer efficiency at the Förster radius and matched lifetimes | 1e-7 or exact |
| `photophysics.intersystem_crossing` | the symmetric and antisymmetric population modes | 1e-7 or exact |
| `photophysics.exciton_annihilation` | the Bernoulli equation solution and two-particle balance | 1e-7 or exact |
| `photophysics.optical_shelving` | the two-state saturation limit without shelving | 1e-7 or exact |
| `polymers.step_growth` | the balanced Carothers growth law | 1e-7 or exact |
| `polymers.living_growth` | the shifted Poisson variance and monomer balance | 1e-7 or exact |
| `polymers.chain_scission` | one additional fragment per broken bond at the bond half-life | 1e-7 or exact |
| `polymers.copolymer_drift` | the ideal random copolymer limit | 1e-7 or exact |
| `polymers.polymer_relaxation` | the Prony series and recoverable energy | 1e-7 or exact |

## Molecular model checks

The bond spectrum test compares the frequency-corrected Raman ratio with the quantum
oscillator population ratio to 1e-12 relative error. The polymer aging test checks both
repeat-unit conservation and half the original bond count after one bond half-life.
For copolymer reactivity ratios 2 and 0.5, the rate ratio reduces to 2A/B. Integrating
gives constant A/B², tested alongside total monomer decay to 1e-8 relative error.

These are checks of idealized equations. Experimental line intensities can also depend
on the instrument response. The chain models omit spatial correlations.

## Motion tools

The new Motion tools use exact relations and checks independent of the implementation. The test suite
checks each example against its declared output fields and citation record, repeats all 30 Motion
examples bit-for-bit, then checks the following identities and invalid-input cases:

| Group | Tools | Independent check |
| --- | --- | --- |
| Kinematics | `linear_kinematics`, `relative_motion`, `stopping_distance`, `projectile_state`, `horizontal_projectile`, `free_fall` | Constant-acceleration equations, signed relative velocity, the ballistic parabola and the first return to the landing surface. |
| Rotation | `angular_kinematics`, `circular_motion`, `centripetal_force`, `rotational_energy`, `angular_acceleration`, `parallel_axis`, `rolling_motion`, `gyroscopic_precession` | Fixed-axis kinematics, centripetal-force balance, rotational work and energy, the parallel-axis theorem, no-slip speed and the fast-spin precession limit. |
| Oscillators | `spring_state`, `spring_frequency`, `harmonic_state`, `pendulum_energy`, `physical_pendulum_period`, `torsion_pendulum_period` | Exact harmonic state, conserved oscillator energy and the small-angle physical and torsion pendulum periods. |
| Impacts | `impulse`, `momentum_balance`, `center_of_mass`, `reduced_mass`, `restitution_coefficient`, `collision_energy` | Momentum change equals impulse; mass-weighted centre velocity and position; reduced mass; relative separation speed; kinetic-energy accounting. |
| Orbits | `circular_orbit_speed`, `escape_speed`, `vis_viva_speed`, `orbital_angular_momentum` | Circular-orbit vis-viva limit, parabolic escape threshold, specific orbital energy and radial/transverse velocity decomposition. |

Domain checks reject negative elapsed time, zero deceleration, zero radius, zero spin for the gyroscope
approximation, a physical pendulum with a pivot at its centre of mass, zero-duration impulses,
non-approaching pre-impact velocities, and invalid vis-viva inputs. These idealized tools do not
include air resistance, friction, finite-size impacts or perturbing third bodies unless their schema
explicitly says otherwise.

## Gravity tools

The 30 Gravity tools are checked against formula identities, shell and sphere limits, and independent
Kepler relations. Their registry examples are schema checked and run by the catalog tests. Every
Gravity example is also called twice to check deterministic output. Invalid radii, singular point
fields, impossible finite spans and unbound eccentricities are rejected at the named argument.

| Group | Tools | Independent check |
| --- | --- | --- |
| Point fields and bulk properties | `gravitational_force`, `gravitational_field`, `gravitational_potential`, `gravitational_potential_energy`, `gravitational_parameter`, `surface_gravity`, `mass_from_surface_gravity`, `radius_from_surface_gravity`, `mean_density`, `mass_from_density_radius` | Inverse-square field and potential; gravity and density conversions round-trip against the same mass and radius. |
| Spheres and shells | `uniform_sphere_field`, `spherical_shell_field`, `uniform_sphere_binding_energy`, `uniform_sphere_central_pressure` | Interior linear field, exterior point-mass limit, constant shell potential inside, and closed-form uniform-sphere energy and pressure. |
| Tides and disruption scales | `tidal_acceleration`, `tidal_force`, `hill_radius`, `laplace_sphere_of_influence`, `fluid_roche_limit`, `roche_critical_density` | Exact near-side minus far-side inverse-square acceleration; stated Hill, Laplace, fluid Roche and supplied-shape-factor density relations. |
| Collapse and instability | `free_fall_collapse_time`, `jeans_length`, `jeans_mass` | Pressure-free homogeneous collapse time and the classical Jeans wavelength and associated half-wavelength sphere mass. |
| Elliptic orbits | `kepler_period`, `semimajor_axis_from_period`, `orbit_apsides`, `elements_from_apsides`, `kepler_equation`, `true_anomaly`, `orbital_radius` | Kepler period inversion, apsis conversion, small-residual eccentric anomaly, and radius consistency across eccentric and true anomalies. |

These are idealized Newtonian calculations. The homogeneous-sphere formulas assume constant density; the Roche and sphere-of-influence formulas are approximations with the stated model assumptions; the orbit conversions cover bound ellipses, not perturbed or dissipative trajectories. The Jeans calculation uses the classical infinite uniform-medium criterion.

## Additional tools by category

See the [research index](research/README.md) for each tool's paper. The checks below use
relative error for nonzero values and absolute error for zero targets.

| Module | Compared with | Bound in the test |
| --- | --- | --- |
| `charged.cyclotron` | centripetal force balance | 1e-7 or exact |
| `gravity.orbit_transfer` | transfer angular momentum and Kepler period | 1e-7 or exact |
| `contact.normal_impact` | momentum and relative rebound speed | 1e-7 or exact |
| `thermo.blackbody_peak` | Wien displacement and integrated flux at 1000 K | 1e-7 or exact |
| `optics.quarter_wave` | destructive interference at the design wavelength | 1e-7 or exact |
| `kinetics.intermediate_peak` | the difference of two exponentials | 1e-7 or exact |
| `quantum.box_transition` | an electron in a one nanometre well | 1e-7 or exact |
| `relativity.gravitational_redshift` | coincident static observers | 1e-7 or exact |
| `fluids.shock_inversion` | the Mach two jump in air | 1e-7 or exact |
| `circuits.resonance_design` | resonant reactance cancellation | 1e-7 or exact |
| `elasticity.elastic_inversion` | a two-to-one speed ratio | 1e-7 or exact |
| `acoustics.cavity_design` | a unit reduced wavelength | 1e-7 or exact |
| `photonics.compton_edge` | energy sharing at half the electron rest energy | 1e-7 or exact |
| `nonlinear.pendulum_shift` | the quarter-turn elliptic integral | 1e-7 or exact |
| `coherence.landau_zener` | a fifty percent crossing | 1e-7 or exact |
| `astrodynamics.hill_closure` | the shear of a neighboring circular orbit | 1e-7 or exact |
| `transport.velocity_memory` | exponential memory at the correlation half-life | 1e-7 or exact |
| `equilibria.diprotic_buffer` | symmetric midpoint proton variance | 1e-7 or exact |
| `thermochemistry.van_t_hoff` | a unit log change over a doubling of temperature | 1e-7 or exact |
| `reaction_dynamics.dimer_relaxation` | balanced unit forward and reverse fluxes | 1e-7 or exact |
| `interfaces.langmuir_loading` | half saturation at reciprocal affinity | 1e-7 or exact |
| `spectroscopy.morse_fit` | a ten-quantum well | 1e-7 or exact |
| `ensembles.mode_entropy` | the entropy of a geometric distribution with mean one | 1e-7 or exact |
| `photophysics.transfer_distance` | the half-efficiency distance | 1e-7 or exact |
| `polymers.copolymer_azeotrope` | the instantaneous Mayo–Lewis composition | 1e-7 or exact |

## Adaptive simulations

The physics, reaction and surface time-domain models listed above use the existing Dormand–Prince integrator with local relative tolerance
1e-10 and absolute tolerance 1e-13. The tests use relative error for nonzero targets and absolute
error at zero. Local tolerances do not guarantee global accuracy. Energy and norm checks can
detect drift but cannot establish phase accuracy. Long chaotic trajectories may diverge even
when invariants agree. The orbital models have no collision or surface event detection.

For an independent restart check, run `dist/newtonic plan examples/plans/heat_exchange.json`.
Compare both temperatures in `resumed` and `direct`. They should agree within 1e-7 K, while
the two integrations can take different numbers of steps.

## Closed-form checks

The circuits, elasticity, acoustics and photon tests use relative error for nonzero targets,
absolute error for residuals near zero and exact comparisons for representable identities.
Each model has a separate rejection test. The catalog test also executes every example twice
and checks the returned field names and order.

## Known limits

- **Slow contacts are timed to first order.** An impact that closes less than 1/50 of a radius per step
  is found at the end of the step. Faster ones are timed exactly. Shorten `dt` for rolling and stacks.
- **`solids` checks contacts once a step.** Something that moves further than its own thickness in one
  step can pass through a thin solid. `world` times the impacts of balls exactly.
- **`solids` suits masses within a factor of about 100.** A box 300 times heavier than those under it
  still stands; at 1,000 times the stack sinks, and pins under far heavier loads stretch. More
  `iterations` and shorter steps help.
- **Tall stacks settle slowly.** Ten boxes still sway at under 1 mm/s after 10 s with 20 sweeps a step.
- **Energy with symplectic integrators oscillates** instead of drifting. That holds for a fixed `dt`
  and orbits it resolves; close encounters need softening or a shorter step.
- **Drag is quadratic with a constant coefficient.** There is no Mach or altitude dependence.
- **Van der Waals pressure has no Maxwell construction,** so it is unphysical inside the two-phase region.
- **Direct summation**, the default, makes gravity O(n²). The tree is O(n log n), but its forces are
  not equal and opposite, so momentum is conserved only to the force error.
- **`radau5` solves dense equations,** so its cost grows as the cube of the number of unknowns. It suits
  tens of unknowns, not thousands. Near an equilibrium of enormous opposing rates its steps can stay
  short, and a long run may fail with `NotConverged`. An exact Jacobian does not cure that, so the
  likely cause is rounding in the rates themselves.
- **`fluids.Tube` needs gas everywhere.** It fails rather than carry on when a cell reaches a vacuum.

## Reproducibility

The library has no clock, file, network or random access, so the same input gives the same output on
the same build. A test checks this for every tool. Bit-for-bit equality between CPU architectures or
compiler versions is not promised.

## Independent response checks

After building the CLI, run `python3 scripts/check_analysis.py` with Python 3.10
or newer. This local check uses the standard library and separate equations for the
25 example curves. It exercises all ten methods per curve, including direct Fourier
sums, barycentric interpolation, a finer three-point derivative and composite Simpson
integration. The derivative comparisons use a tolerance of 1e-4 and the integral
comparison uses 1e-6. Other comparisons use 1e-10. Each allows either a relative
error or an absolute error scaled to the corresponding response or output unit.

The peak check compares the returned height with the independent equation at the
reported coordinate and with the largest of 65 sample values. It cannot prove a
global maximum. These comparisons apply to the catalog examples only. The Blood
tests also check invalid intervals, singular regressions, an equal-rate cascade and
a phase-shifted sinusoid.

## Simulation domains

The tests in `newtonic/simulations` run with `blood test`. Bounds below are
absolute except for dimensionless ratios. See the [model guide](SIMULATIONS.md)
for assumptions and publication records.

| Systems | Test | Tolerance |
| --- | --- | --- |
| Lorenz and Rössler | Nonzero equilibrium and quarter-turn rotation | Exact and 1e-9 |
| Chua | Odd symmetry across the piecewise breakpoint | 1e-11 |
| Phase locking and Toda | Common phase, total momentum and bond energy | 1e-12, 1e-11 and 1e-9 |
| Junction and laser | Stationary critical bias and pumped equilibrium | 1e-14 or exact |
| Gilbert | Unit length, axial alignment and antiparallel fixed point | 1e-14 or exact |
| Hénon and kicked rotor | One-step coordinates, free momentum and iteration cap | 1e-14 or exact |
| Inspiral | Separation and frequency ratios after 15/16 of formal lifetime | 1e-13 |
| Dust expansion | Comoving mass ratio | 1e-13 |
| Avrami and Maxwell | Complementary fractions and stress after one relaxation time | 1e-14 |
| Horton | Integrated depth for constant and decaying infiltration capacity | 1e-14 |

# Using Newtonic from an AI agent

Three ways in, all over the same tools.

## MCP

`newtonic mcp` serves every tool on stdin and stdout. For clients that take a JSON configuration:

```json
{
  "mcpServers": {
    "newtonic": { "command": "/path/to/newtonic", "args": ["mcp"] }
  }
}
```

Each scientific tool has an input schema with units, an output schema and an example in its description.
Results come back as structured content and as text. `run_plan` runs several tools in one call.

## Publication lookup

Send `{"tool":"rabi_motion"}` to the MCP tool `cite`, or run `newtonic cite rabi_motion`.
The response is the paper record alone. No numerical inputs, model execution or network
access are required. The [index](research/README.md) explains how each paper relates to
the model. Use the DOI URL to consult the publisher. No paper text is bundled.

## Command line

```sh
newtonic catalog                                   # every tool and schema, as one JSON array
newtonic describe orbit_elements                   # one tool
newtonic call carnot '{"hot":500,"cold":300}'      # {"efficiency":0.4}
echo '{"hot":500}' | newtonic call carnot          # reads stdin without a second argument
```

`catalog` maps directly onto the tool definitions of common LLM APIs: `name`, `description` and
`input_schema`.

| Exit code | Meaning |
| --- | --- |
| 0 | Result on stdout |
| 1 | Refused, with an error object on stdout; or an input/output failure, with a message on stderr |
| 2 | Wrong usage, with help on stderr |

## Errors a model can act on

```json
{"error":{"kind":"invalid_input","at":"cold","message":"is required"}}
```

For `invalid_input`, `at` is the path of the argument at fault, such as `bodies[0].velocity`. For the
other kinds it names the stage that failed. `kind` is one of:

| Kind | What to do |
| --- | --- |
| `invalid_input` | Correct the argument named by `at` |
| `not_converged` | Loosen the request, or split it up |
| `non_finite` | The result overflowed: check magnitudes and units, or shorten `dt` |
| `unknown_tool` | Read the catalog |

Unknown and repeated arguments are refused, so a misspelt name cannot silently fall back to a default.

## Plans

A plan runs up to 64 tools in order. `{"$ref": "id.field"}` anywhere in `args` stands for an earlier
result, and further dots reach into arrays: `"later.position.0"`.

```json
{
  "steps": [
    {"id": "orbit", "tool": "orbit_elements",
     "args": {"position": [7000000,0,0], "velocity": [0,7800,1000], "mu": 398600441800000}},
    {"id": "later", "tool": "orbit_propagate",
     "args": {"position": [7000000,0,0], "velocity": [0,7800,1000], "mu": 398600441800000,
              "time": {"$ref": "orbit.period"}}}
  ]
}
```

References may copy at most a million values in all, and a plan stops once it has done as much work as
four calls at their limits. The result maps each `id` to that step's output. The first failure stops the plan, and its `at` starts
with the step's id: `later.time`.

### How to connect tools

A reference copies a number without changing its units. Use `describe` to check the output and
input descriptions before connecting them. These examples include checks you can repeat.

- [Resonance](../examples/plans/resonance.json) uses the same component values at both frequencies.
  The ratio of `edge.power` to `peak.power` should be 0.5 within rounding.
- [Sound level](../examples/plans/sound_level.json) uses the far-field approximation. Both steps
  should give the same intensity. Doubling the radius lowers the level by about 6.02 dB.
- [Filtered beam](../examples/plans/filtered_beam.json) gives about 3.68 mW after the filter.
  Increasing absorption reduces the photon rate. At a fixed wavelength the energy per photon
  stays constant, so the stopping voltage stays at about 0.607 V. The model does not predict
  photocurrent.

## From Blood

```blood
let args = std.json.Value.parse(r#"{"hot":500,"cold":300}"#)?
let result = newtonic.agent.call("carnot", args)?
```

`newtonic.agent.tools()` returns the registry itself, and `newtonic.agent.run_plan` runs plans. For typed
access without JSON, call the physics modules directly.

## Linear circuits

| Tool | Example arguments | Model limits |
| --- | --- | --- |
| `rc_step` | `{"resistance":1000.0,"capacitance":1e-06,"voltage":5.0,"initial":0.0,"time":0.001}` | Ideal series resistor and capacitor, constant source |
| `rl_step` | `{"resistance":1000.0,"inductance":0.1,"voltage":5.0,"initial":0.0,"time":0.001}` | Linear inductor without saturation |
| `series_resonance` | `{"resistance":1000.0,"inductance":0.1,"capacitance":1e-06}` | Series RLC with frequency-independent losses |
| `series_impedance` | `{"resistance":1000.0,"inductance":0.1,"capacitance":1e-06,"frequency":500.0,"voltage":10.0}` | Sinusoidal steady state with RMS input |
| `loaded_divider` | `{"voltage":12.0,"upper":1000.0,"lower":1000.0,"load":1000.0}` | Resistive DC load in parallel with the lower leg |

## Linear elasticity

| Tool | Example arguments | Model limits |
| --- | --- | --- |
| `axial_bar` | `{"young":200000000000.0,"area":0.001,"length":2.0,"force":1000.0}` | Small strain, no buckling or plasticity |
| `cantilever_tip` | `{"young":200000000000.0,"second_moment":8e-06,"length":2.0,"force":1000.0}` | Euler–Bernoulli beam, small rotation, no shear deflection |
| `column_buckling` | `{"young":200000000000.0,"second_moment":8e-06,"length":2.0,"area":0.001,"factor":1.0}` | Perfect slender column, elastic onset only, no design factors |
| `shaft_twist` | `{"shear":80000000000.0,"outer":0.025,"inner":0.01,"length":2.0,"torque":100.0}` | Uniform circular section, elastic torsion |
| `elastic_speeds` | `{"young":200000000000.0,"poisson":0.3,"density":7850.0}` | Infinite isotropic elastic medium, no attenuation |

## Acoustics

| Tool | Example arguments | Model limits |
| --- | --- | --- |
| `plane_sound` | `{"density":1.2,"speed":343.0,"pressure":1.0,"reference":2e-05}` | Travelling plane wave, positive RMS pressure |
| `sound_interface` | `{"incident":412.0,"other":1480000.0}` | Normal incidence, real impedances, no mode conversion |
| `sound_doppler` | `{"speed":343.0,"frequency":440.0,"source":30.0,"receiver":0.0}` | Collinear subsonic motion, stationary medium |
| `helmholtz_resonator` | `{"speed":343.0,"area":0.0003,"volume":0.002,"length":0.04}` | Compact cavity, single neck, negligible damping |
| `spherical_sound` | `{"density":1.2,"speed":343.0,"power":1.0,"radius":5.0}` | Far field, no absorption or reflections |

## Photon physics

| Tool | Example arguments | Model limits |
| --- | --- | --- |
| `photon_beam` | `{"wavelength":5e-07,"power":0.01}` | Monochromatic light in vacuum |
| `photoelectric_effect` | `{"energy":4e-19,"work":3e-19}` | Single-photon emission, no yield or surface corrections |
| `compton_scattering` | `{"wavelength":1e-11,"angle":1.57}` | Stationary free electron, single scattering |
| `radiation_pressure` | `{"power":0.01,"area":0.0001,"reflectance":0.8}` | Normal incidence, opaque target, specular reflection |
| `optical_attenuation` | `{"power":0.01,"coefficient":25.0,"distance":0.04}` | Uniform absorption without scattering or saturation |

## Time-domain simulations

The following four groups use seconds for elapsed time. All angular rates are in radians per
second unless a field explicitly specifies Hz. Each call starts from its supplied or documented
initial state. Request several times from that same state to sample a trajectory.

- [Rabi cycle](../examples/plans/rabi_cycle.json) samples a resonant drive of π rad/s. Convert
  the returned Bloch coordinate to excited population with `(1 + z) / 2`.
- [Heat exchange](../examples/plans/heat_exchange.json) restarts a time-independent system by
  forwarding both temperatures. Restarting a driven system can reset its drive phase.

The integer `steps` includes accepted and rejected attempts. Zero elapsed time costs zero steps.
Each solve allows 20,000 attempts and charges its fraction of that budget to the plan. A solver
failure can indicate rapid oscillation, stiffness or a singular trajectory. Inspect the model
limits and shorten the time interval before retrying.

## Nonlinear motion

| Tool | Example arguments | Model limits |
| --- | --- | --- |
| `duffing_motion` | `{"position":1.0,"velocity":0.0,"frequency":1.0,"cubic":0.5,"drag":0.0,"drive":0.0,"omega":2.0,"time":1.0}` | Cubic restoring force, finite time before escape |
| `van_der_pol` | `{"position":1.0,"velocity":0.0,"frequency":1.0,"rate":1.0,"scale":1.0,"time":1.0}` | Non-stiff regimes |
| `parametric_motion` | `{"position":1.0,"velocity":0.0,"frequency":1.0,"depth":0.3,"omega":2.0,"time":1.0}` | Prescribed cosine modulation |
| `pendulum_motion` | `{"angle":1.5,"spin":0.0,"length":1.0,"gravity":9.81,"torque":0.0,"time":1.0}` | Point bob and rigid massless arm |
| `coupled_springs` | `{"left":1.0,"right":0.0,"frequency":1.0,"coupling":1.5,"time":1.0}` | Equal masses and linear springs |

## Quantum dynamics

| Tool | Example arguments | Model limits |
| --- | --- | --- |
| `rabi_motion` | `{"drive":2.0,"detuning":1.0,"time":1.0}` | Rotating wave approximation, coherent drive |
| `bloch_decay` | `{"drive":1.0,"decay":1.0,"dephasing":0.2,"time":1.0}` | Resonant drive, zero-temperature bath |
| `avoided_crossing` | `{"drive":2.0,"detuning":1.0,"sweep":-2.0,"time":1.0}` | Finite linear sweep in the diabatic basis |
| `cavity_exchange` | `{"coupling":1.0,"atomic_loss":0.1,"cavity_loss":0.1,"time":1.0}` | One excitation, no pumping |
| `lambda_transfer` | `{"pump":2.0,"stokes":2.0,"time":1.0}` | Exact two-photon resonance without loss |

## Orbital dynamics

| Tool | Example arguments | Model limits |
| --- | --- | --- |
| `hill_motion` | `{"motion":1.0,"radial":1.0,"along":0.0,"vx":0.0,"vy":-2.0,"time":1.0}` | Small separation relative to circular orbital radius |
| `tidal_libration` | `{"motion":1.0,"shape":0.5,"angle":0.5,"spin":0.0,"time":1.0}` | Planar principal-axis rotation, prescribed circular orbit |
| `orbital_drag` | `{"mu":1.0,"radius":2.0,"speed":0.6,"drag":0.1,"time":1.0}` | Point mass, constant linear drag, no surface detection |
| `oblate_orbit` | `{"mu":1.0,"radius":2.0,"speed":0.6,"reference":1.0,"quadrupole":0.01,"time":1.0}` | Exterior field only, no surface detection |
| `pulsar_spin` | `{"frequency":100.0,"timescale":100.0,"index":3.0,"time":1.0}` | Constant braking index, no glitches |

## Heat and mass transport

| Tool | Example arguments | Model limits |
| --- | --- | --- |
| `thermal_exchange` | `{"temperature":400.0,"other":300.0,"capacity":10.0,"second":20.0,"conductance":5.0,"time":1.0}` | Uniform temperatures and constant heat capacities |
| `radiative_cooling` | `{"temperature":400.0,"bath":300.0,"capacity":10.0,"area":1.0,"emissivity":0.8,"time":1.0}` | Unit view factor, fixed emissivity, no convection |
| `thermal_wave` | `{"wave_number":1.0,"diffusivity":1.0,"relaxation":0.25,"amplitude":10.0,"time":1.0}` | One spatial mode in a homogeneous material |
| `tracer_mode` | `{"wave_number":1.0,"diffusivity":1.0,"speed":2.0,"loss":0.1,"amplitude":1.0,"time":1.0}` | Periodic domain, signed perturbation about a mean |
| `brownian_spread` | `{"diffusivity":0.5,"relaxation":1.0,"time":1.0}` | Ensemble moments in one dimension without confinement |

## Chemistry conventions

- Enter concentrations in mol/m³ and molar energies in J/mol. The acid solver expects
  concentration-based constants in those units. For example, a water ion product of
  1e-14 (mol/L)² becomes 1e-8 (mol/m³)².
- pH and pKa use decimal logarithms. The redox and free-energy tools use natural logarithms
  of dimensionless activity ratios. In the [redox plan](../examples/plans/redox_balance.json),
  setting log Q equal to log K gives zero cell potential.
- The [decay plan](../examples/plans/chemical_decay.json) uses an Eyring rate at 300 K.
  The ramp approximates its temperature dependence with a constant Arrhenius activation
  energy of 75,000 + R × 300 ≈ 77,494.34 J/mol. The two laws agree in slope at the starting
  temperature. The approximation becomes less accurate over larger temperature ranges.
- Reaction and surface dynamics return the final state and count up to 20,000 adaptive
  step attempts per solve. The explicit solver is intended for non-stiff systems. For
  stiff mass-action networks use `reaction_kinetics` with its implicit solver.
- Surface coverages are fractions. Electrode resistance and capacitance are normalized
  by area in Ω m² and F/m² respectively. The current output is a density.

## Chemical equilibria

| Tool | Example arguments | Model limits |
| --- | --- | --- |
| `acid_balance` | `{"total":1.0,"ka":0.01,"kw":1e-08}` | Ideal dilute solution, no background salt |
| `diprotic_speciation` | `{"total":1.0,"ph":6.0,"first":4.0,"second":8.0}` | Fixed pH, ideal activities |
| `pair_association` | `{"left":2.0,"right":3.0,"kd":2.0}` | One-to-one association with ideal activities |
| `salt_precipitation` | `{"cation":3.0,"anion":2.0,"product":2.0}` | Fixed volume, ideal solution, no complexation |
| `binary_flash` | `{"feed":0.5,"light":2.0,"heavy":0.5}` | Two phases with prescribed constant partition ratios |

## Chemical thermodynamics

| Tool | Example arguments | Model limits |
| --- | --- | --- |
| `reaction_free_energy` | `{"temperature":400.0,"reference":300.0,"enthalpy":-30000.0,"entropy":-75.0,"capacity":20.0}` | Constant heat capacity and fixed standard states |
| `transition_rate` | `{"temperature":400.0,"barrier":80000.0,"activation_entropy":-20.0,"transmission":1.0}` | Single transition state with first-order decay |
| `regular_solution` | `{"temperature":400.0,"fraction":0.5,"interaction":8000.0}` | Symmetric mean-field mixture with pure-component references |
| `vapor_curve` | `{"temperature":400.0,"reference":300.0,"pressure":3500.0,"latent":40000.0}` | Constant vaporization enthalpy, ideal vapor and negligible liquid volume |
| `redox_potential` | `{"temperature":400.0,"standard":0.4,"electrons":2.0,"log_quotient":1.0}` | Reversible cell, no polarization losses |

## Reaction dynamics

| Tool | Example arguments | Model limits |
| --- | --- | --- |
| `reversible_dimer` | `{"initial":1.0,"association":1.0,"reverse":0.5,"time":1.0}` | Well mixed, no higher aggregates |
| `reaction_cascade` | `{"initial":1.0,"first":1.0,"second":0.75,"side":0.25,"time":1.0}` | First-order irreversible network |
| `temperature_ramp` | `{"initial":1.0,"temperature":300.0,"ramp":10.0,"activation":40000.0,"rate":0.5,"time":1.0}` | Prescribed heating without reaction heat feedback |
| `mixed_reactor` | `{"feed":2.0,"residence":1.0,"forward":1.0,"reverse":0.5,"time":1.0}` | Ideal mixing and equal inlet and outlet flow |
| `photoisomerization` | `{"initial":1.0,"forward":1.0,"reverse":0.5,"thermal":0.5,"time":1.0}` | Uniform illumination, effective first-order rates |

## Surface and electrochemical dynamics

| Tool | Example arguments | Model limits |
| --- | --- | --- |
| `competitive_adsorption` | `{"first":1.0,"second":2.0,"loss_a":1.0,"loss_b":1.0,"time":1.0}` | Single layer, no lateral interactions |
| `dissociative_uptake` | `{"uptake":1.0,"release":0.5,"time":1.0}` | Mean-field pair probabilities, rates per site |
| `surface_turnover` | `{"uptake":1.0,"release":0.5,"reaction":0.5,"time":1.0}` | Constant feed, no product readsorption |
| `film_transfer` | `{"bulk":2.0,"transfer":0.001,"thickness":0.001,"reaction":1.0,"time":1.0}` | Lumped film with uniform concentration |
| `electrode_step` | `{"temperature":298.15,"voltage":0.05,"resistance":1.0,"capacitance":0.5,"exchange":0.01,"time":1.0}` | Fixed activities, symmetric transfer, no diffusion limitation |

## Molecular model conventions

Use ordinary frequencies in Hz, vacuum wavelengths in metres and masses in kg per molecule.
Divide wavenumbers in 1/m by 100 to obtain conventional inverse centimetres. The Morse depth
is in joules per molecule. The harmonic zero-point energy is in joules per mole.

- [Bond spectrum](../examples/plans/bond_spectrum.json) uses the same mode and temperature
  for both results. Divide the anti-Stokes to Stokes intensity ratio by the fourth power
  of the Stokes to anti-Stokes wavelength ratio. The result should equal n/(1+n), where n
  is the mean vibrational occupation.
- The rotor sum includes J = 0 through the supplied cutoff. Repeat with a larger cutoff
  and compare the energy and partition sum. The last population alone does not bound the
  omitted tail.
- [Polymer aging](../examples/plans/polymer_aging.json) assumes one seed unit per chain.
  The second stage stops growth and tracks only the polymer. Add unreacted monomer back
  when comparing total repeat units before and after fragmentation.
- Excited-state and polymer simulations report the state after the specified elapsed time
  in seconds. Each uses at most 20,000 adaptive step attempts. Use these models for
  non-stiff regimes and avoid interpreting small numerical residuals as measured populations.

## Molecular spectroscopy

| Tool | Example arguments | Model limits |
| --- | --- | --- |
| `bond_vibration` | `{"mass":1e-26,"stiffness":400.0}` | Isolated harmonic bond with no mode mixing |
| `rotor_line` | `{"mass":1e-26,"length":1e-10,"level":2.0}` | Rigid rotor, line positions only |
| `morse_line` | `{"frequency":10000000000000.0,"depth":6.62607015e-20,"level":1.0}` | Single Morse coordinate below dissociation |
| `raman_pair` | `{"laser":5e-07,"frequency":10000000000000.0,"temperature":300.0}` | Nonresonant scattering, equal collection efficiencies |
| `doppler_profile` | `{"center":500000000000000.0,"offset":100000000.0,"particle":5e-26,"temperature":300.0}` | Nonrelativistic thermal motion without collisional broadening |

## Statistical thermodynamics

| Tool | Example arguments | Model limits |
| --- | --- | --- |
| `vibrational_ensemble` | `{"frequency":10000000000000.0,"temperature":300.0}` | Independent harmonic mode |
| `conformer_population` | `{"temperature":300.0,"energy":5000.0,"weight":3.0}` | Two families with temperature-independent energies and statistical weights |
| `translation_entropy` | `{"temperature":300.0,"pressure":100000.0,"particle":6.6335209e-26}` | Classical dilute gas, excludes internal states |
| `rotational_ensemble` | `{"temperature":300.0,"constant":50000000000.0,"cutoff":100.0}` | Finite sum, increase the cutoff to check convergence |
| `isotope_exchange` | `{"temperature":300.0,"light_a":10000000000000.0,"heavy_a":8000000000000.0,"light_b":20000000000000.0,"heavy_b":16000000000000.0}` | One mode per environment, all other partition factors cancel |

## Excited-state dynamics

| Tool | Example arguments | Model limits |
| --- | --- | --- |
| `fluorescence_quench` | `{"radiative":1.0,"dark":0.5,"quenching":0.25,"concentration":2.0,"time":1.0}` | Single excited state, fixed quencher reservoir |
| `resonance_transfer` | `{"lifetime":1.0,"radius":5e-09,"distance":5e-09,"acceptor":2.0,"time":1.0}` | One isolated pair with irreversible energy transfer |
| `intersystem_crossing` | `{"forward":1.0,"back":1.0,"singlet_loss":0.5,"triplet_loss":0.5,"time":1.0}` | First-order rates and no repumping |
| `exciton_annihilation` | `{"decay":1.0,"pair":0.5,"initial":1.0,"time":1.0}` | Homogeneous exciton population, constant pair coefficient |
| `optical_shelving` | `{"pump":1.0,"decay":1.0,"trap":0.5,"recovery":0.2,"time":1.0}` | Incoherent pump, no stimulated emission |

## Polymer dynamics

| Tool | Example arguments | Model limits |
| --- | --- | --- |
| `step_growth` | `{"first":2.0,"second":2.0,"rate":1.0,"time":1.0}` | Equal reactivity, no branching or ring closure |
| `living_growth` | `{"monomer":10.0,"chains":1.0,"propagation":1.0,"time":1.0}` | Instantaneous initiation, no termination, identical repeat masses |
| `chain_scission` | `{"initial":1.0,"degree":9.0,"rate":1.0,"time":1.0}` | No recombination or loss of fragments |
| `copolymer_drift` | `{"first":2.0,"second":1.0,"ratio_a":2.0,"ratio_b":0.5,"rate":1.0,"time":1.0}` | Terminal model with prescribed overall conversion kinetics |
| `polymer_relaxation` | `{"strain":0.01,"plateau":100.0,"fast":300.0,"slow":200.0,"short":0.5,"long":2.0,"time":1.0}` | Linear viscoelasticity at constant temperature |

## Additional examples from the original 25 categories

| Tool | Example arguments | Model limits |
| --- | --- | --- |
| `cyclotron` | `{"mass":2.0,"charge":3.0,"field":4.0,"speed":12.0}` | Nonrelativistic motion perpendicular to the field |
| `orbit_transfer` | `{"mu":1.0,"start":1.0,"finish":3.0}` | Coplanar two-body transfer, instantaneous burns |
| `normal_impact` | `{"left":2.0,"right":1.0,"first":3.0,"second":0.0,"restitution":0.5}` | Constant normal restitution, no friction |
| `blackbody_peak` | `{"temperature":1000.0}` | Ideal blackbody in vacuum |
| `quarter_wave` | `{"incident":1.0,"substrate":4.0,"wavelength":8e-07}` | Lossless isotropic media |
| `intermediate_peak` | `{"initial":1.0,"first":1.0,"second":2.0}` | Initially pure A, irreversible steps |
| `box_transition` | `{"mass":9.1093837139e-31,"width":1e-09}` | Infinite barriers and nonrelativistic particle |
| `gravitational_redshift` | `{"mass":2e+30,"emitter":10000.0,"receiver":20000.0,"frequency":100.0}` | Schwarzschild exterior, stationary observers |
| `shock_inversion` | `{"ratio":4.5,"gamma":1.4}` | Ideal gas, stationary normal shock |
| `resonance_design` | `{"frequency":100.0,"quality":5.0,"resistance":10.0}` | Ideal lumped components |
| `elastic_inversion` | `{"density":1000.0,"longitudinal":2000.0,"transverse":1000.0}` | Homogeneous isotropic elastic solid |
| `cavity_design` | `{"speed":340.0,"area":0.01,"length":0.1,"frequency":100.0}` | Compact cavity with end correction included in length |
| `compton_edge` | `{"energy":1e-13}` | Stationary free electron |
| `pendulum_shift` | `{"length":1.0,"amplitude":1.0,"gravity":9.81}` | Undamped libration |
| `landau_zener` | `{"drive":1.0,"sweep":2.0}` | Infinite linear sweep without decoherence |
| `hill_closure` | `{"motion":1.0,"radial":2.0,"along_speed":-3.0}` | Linearized motion near a circular orbit |
| `velocity_memory` | `{"diffusivity":2.0,"relaxation":2.0,"time":1.0}` | One-dimensional stationary Langevin motion |
| `diprotic_buffer` | `{"total":1.0,"ph":6.0,"first":4.0,"second":8.0}` | Ideal solute contribution excluding water |
| `van_t_hoff` | `{"cold":300.0,"hot":600.0,"log_cold":0.0,"log_hot":1.0}` | Temperature-independent reaction enthalpy |
| `dimer_relaxation` | `{"total":3.0,"association":1.0,"reverse":1.0}` | Linearized around a closed-system equilibrium |
| `langmuir_loading` | `{"pressure":100.0,"affinity":0.01,"capacity":2.0}` | Independent equivalent sites |
| `morse_fit` | `{"fundamental":9500000000000.0,"hot_band":9000000000000.0}` | Single Morse mode with both upper states bound |
| `mode_entropy` | `{"frequency":10000000000000.0,"temperature":300.0}` | Independent harmonic oscillator |
| `transfer_distance` | `{"radius":5e-09,"lifetime":4e-09,"quenched":2e-09}` | One pair, no other quenching mechanism |
| `copolymer_azeotrope` | `{"ratio_a":0.5,"ratio_b":0.25}` | Terminal model, unique interior composition |

## Response analyses

Use the [model and method tables](ANALYSIS.md) to select one of 250 analyses.
For instance, call `absorption_threshold` with
`{"power":1,"coefficient":1,"lower":0,"upper":2,"target":0.5}`.
Read `coordinate` in metres and inspect `residual` in watts before passing the
result to another tool. For these tools, `cite` returns the method paper with a
nested `model_paper` publication. The same pair is available through the CLI.

## Additional simulation domains

The [15 simulation examples](SIMULATIONS.md) include inputs, normalization
and original sources. Choose `time` for elapsed evolution or `iterations` for a
map. The map limit is 100,000 updates per call. A zero count returns the
initial coordinates. For the seven adaptive systems, `steps` reports solver
work. A state can be passed between calls using the plan reference syntax.
See [split evolution](../examples/plans/rotor_restart.json).

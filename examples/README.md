# Example plans

Run `newtonic plan examples/plans/rabi_cycle.json` from the project root or extracted starter
kit with the CLI on PATH. For a source build, use `dist/newtonic` instead of `newtonic`.

| Plan | What to check |
| --- | --- |
| [Rotor restart](plans/rotor_restart.json) | Twenty kicks followed by thirty give the same state as fifty in one call. Requires a source build. |
| [Half power](plans/half_power.json) | The forward model at the inferred distance transmits 0.5 W. Requires a source build. |
| [Orbit period](plans/orbit_period.json) | The propagated satellite returns to its initial position. |
| [Resonance](plans/resonance.json) | Power at the band edge is half the peak power. |
| [Sound level](plans/sound_level.json) | Both models predict the same intensity. |
| [Filtered beam](plans/filtered_beam.json) | Absorption reduces photon count without changing photon energy. |
| [Rabi cycle](plans/rabi_cycle.json) | The state inverts and returns. |
| [Heat exchange](plans/heat_exchange.json) | A restarted simulation matches a continuous run. |
| [Chemical decay](plans/chemical_decay.json) | One initial half-life leaves less reactant in the heated sample. |
| [Redox balance](plans/redox_balance.json) | Equilibrium gives zero potential. |
| [Bond spectrum](plans/bond_spectrum.json) | The anti-Stokes wavelength is shorter than the incident wavelength. |
| [Polymer aging](plans/polymer_aging.json) | Fragmentation increases the chain count and reduces mean length. |

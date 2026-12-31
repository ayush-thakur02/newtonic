# Architecture

```text
apps/newtonic_cli      command line and MCP server       caps: Stdio, Env, Fs
      |
newtonic/agent         tool registry, checking, plans    caps: none
      |
newtonic/              science modules                           caps: none
      |
math (Blood)           f64 vectors, matrices, quaternions
```

| Path | Holds |
| --- | --- |
| `newtonic/core/error.blood`, `newtonic/core/constants.blood`, `newtonic/core/testing.blood` | Shared error type and checks, CODATA constants, comparison helpers |
| `newtonic/numerics/ode.blood`, `newtonic/numerics/radau.blood` | General initial-value solvers, explicit and implicit |
| `newtonic/physics/mechanics/mechanics.blood`, `newtonic/physics/space/gravity.blood`, `newtonic/physics/space/barnes_hut.blood`, `newtonic/physics/mechanics/rigid.blood`, `newtonic/physics/mechanics/charged.blood` | Particles, orbits, rotation, charges |
| `newtonic/physics/mechanics/contact.blood`, `newtonic/physics/mechanics/world.blood` | Sphere geometry; balls with exactly timed impacts |
| `newtonic/physics/mechanics/shapes.blood`, `newtonic/physics/mechanics/solids.blood` | Box and capsule geometry; rigid bodies with contacts and joints |
| `newtonic/physics/continuum/thermo.blood` | Gases, radiation, conduction |
| `newtonic/physics/fields/waves.blood` | Strings and membranes |
| `newtonic/chemistry/dynamics/kinetics.blood` | Chemical reactions |
| `newtonic/physics/fields/optics.blood`, `newtonic/core/complex.blood` | Light; complex numbers |
| `newtonic/physics/quantum/quantum.blood` | One particle in one dimension |
| `newtonic/physics/space/relativity.blood` | Special relativity and the field of one mass |
| `newtonic/physics/fields/circuits.blood` | Linear circuits |
| `newtonic/physics/mechanics/elasticity.blood` | Linear elasticity |
| `newtonic/physics/fields/acoustics.blood` | Acoustics |
| `newtonic/physics/fields/photonics.blood` | Photon physics |
| `newtonic/physics/mechanics/nonlinear.blood` | Nonlinear motion |
| `newtonic/physics/quantum/coherence.blood` | Quantum dynamics |
| `newtonic/physics/space/astrodynamics.blood` | Orbital dynamics |
| `newtonic/physics/continuum/transport.blood` | Heat and mass transport |
| `newtonic/chemistry/equilibrium/equilibria.blood` | Chemical equilibria |
| `newtonic/chemistry/equilibrium/thermochemistry.blood` | Chemical thermodynamics |
| `newtonic/chemistry/dynamics/reaction_dynamics.blood` | Reaction dynamics |
| `newtonic/chemistry/dynamics/interfaces.blood` | Surface and electrochemical dynamics |
| `newtonic/chemistry/molecular/spectroscopy.blood` | Molecular spectroscopy |
| `newtonic/chemistry/equilibrium/ensembles.blood` | Statistical thermodynamics |
| `newtonic/chemistry/molecular/photophysics.blood` | Excited-state dynamics |
| `newtonic/chemistry/dynamics/polymers.blood` | Polymer dynamics |
| `newtonic/physics/continuum/fluids.blood` | Gas dynamics and pipe flow |
| `newtonic/agent/` | `spec` (schemas), `args` (checking), `tools` (registry), `call` (calls and plans) |

## Source layout

The folders group implementation files and their tests by subject. Blood namespaces
are explicit, so callers still import the same names. Shared math and input checks live
in `core/`, integration algorithms in `numerics/`, and CLI-independent adapters in
`agent/`. Run `blood check` from the workspace root after moving a file.

## Decisions

**The core has no capabilities.** The compiler then guarantees that no tool can touch the host, and
results depend only on arguments. Everything that does input or output lives in `apps/`.

**One registry row per tool.** The schema, the argument checks, the documentation and the function
come from the same value, so they cannot drift apart. Tests compare each row's declared outputs with
what its example really returns.

**Integrators are chosen per problem.** Orbits and rotation use symplectic methods, whose energy error
stays bounded over long runs. `newtonic.ode` serves everything else, and is the independent check for the
others. Two-body orbits have an exact solution, so they use it.

**Free rotation is split into turns about the principal axes.** Each turn is exact, so angular momentum
is conserved to rounding and the orientation needs no drift correction beyond normalization.

**Contacts use sequential impulses with accumulated clamping.** This is the usual game-physics method:
simple, stable for stacks and exact for isolated impacts. Fast impacts interrupt the step at the moment
of touch, so nothing tunnels. Slow ones wait for the end of the step, which keeps resting stacks from
causing endless tiny events.

**Fail, never NaN.** Physics functions check their inputs and results. JSON cannot carry NaN and would
write `null`, so the agent layer also refuses results that overflow.

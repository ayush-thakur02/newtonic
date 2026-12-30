# Architecture

```text
apps/ichor_cli      command line and MCP server       caps: Stdio, Env, Fs
      |
ichor/agent         tool registry, checking, plans    caps: none
      |
ichor/*.blood       physics                           caps: none
      |
math (Blood)        f64 vectors, matrices, quaternions
```

| Path | Holds |
| --- | --- |
| `ichor/error.blood`, `constants.blood`, `testing.blood` | Shared error type and checks, CODATA constants, comparison helpers |
| `ichor/ode.blood`, `radau.blood` | General initial-value solvers, explicit and implicit |
| `ichor/mechanics.blood`, `gravity.blood`, `barnes_hut.blood`, `rigid.blood`, `charged.blood` | Particles, orbits, rotation, charges |
| `ichor/contact.blood`, `world.blood` | Sphere geometry; balls with exactly timed impacts |
| `ichor/shapes.blood`, `solids.blood` | Box and capsule geometry; rigid bodies with contacts and joints |
| `ichor/thermo.blood` | Gases, radiation, conduction |
| `ichor/waves.blood` | Strings and membranes |
| `ichor/kinetics.blood` | Chemical reactions |
| `ichor/optics.blood`, `complex.blood` | Light; complex numbers |
| `ichor/quantum.blood` | One particle in one dimension |
| `ichor/relativity.blood` | Special relativity and the field of one mass |
| `ichor/fluids.blood` | Gas dynamics and pipe flow |
| `ichor/agent/` | `spec` (schemas), `args` (checking), `tools` (registry), `call` (calls and plans) |

## Decisions

**The core has no capabilities.** The compiler then guarantees that no tool can touch the host, and
results depend only on arguments. Everything that does input or output lives in `apps/`.

**One registry row per tool.** The schema, the argument checks, the documentation and the function
come from the same value, so they cannot drift apart. Tests compare each row's declared outputs with
what its example really returns.

**Integrators are chosen per problem.** Orbits and rotation use symplectic methods, whose energy error
stays bounded over long runs. `ichor.ode` serves everything else, and is the independent check for the
others. Two-body orbits have an exact solution, so they use it.

**Free rotation is split into turns about the principal axes.** Each turn is exact, so angular momentum
is conserved to rounding and the orientation needs no drift correction beyond normalization.

**Contacts use sequential impulses with accumulated clamping.** This is the usual game-physics method:
simple, stable for stacks and exact for isolated impacts. Fast impacts interrupt the step at the moment
of touch, so nothing tunnels. Slow ones wait for the end of the step, which keeps resting stacks from
causing endless tiny events.

**Fail, never NaN.** Physics functions check their inputs and results. JSON cannot carry NaN and would
write `null`, so the agent layer also refuses results that overflow.

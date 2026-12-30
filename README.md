# Newtonic

**A tested physics engine for programs and AI agents, written in [Blood](https://github.com/anomalyco/blood).**

[Agent guide](docs/AGENTS_GUIDE.md) · [Validation](docs/VALIDATION.md) · [Architecture](docs/ARCHITECTURE.md) · [Roadmap](docs/ROADMAP.md)

Language models are poor at arithmetic and worse at integrating equations of motion. Newtonic gives them,
and ordinary programs, physics they can call: 33 tools with JSON Schemas and units, over a library
whose results are checked against exact solutions, conservation laws and independent methods.

> [!WARNING]
> Newtonic is young, and Blood is pre-alpha. Expect breaking changes, and do not use it where a wrong
> answer could hurt someone.

## Try it

You need [Blood 0.0.28](https://github.com/anomalyco/blood#get-started) and Clang 16 or later.

```sh
git clone https://github.com/ayush-thakur02/newtonic && cd newtonic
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

To give the tools to an MCP client, configure it to run `newtonic mcp`. The
[agent guide](docs/AGENTS_GUIDE.md) covers MCP, the command line, errors, and plans that feed one
tool's result into the next.

## What it does

| Module | Physics |
| --- | --- |
| `newtonic.ode` | RK4, adaptive Dormand-Prince 5(4), and Radau IIA for stiff systems |
| `newtonic.mechanics` | Projectiles with drag, damped oscillators, pendulums at any amplitude |
| `newtonic.gravity` | N-body simulation (Verlet, fourth-order Yoshida, optional Barnes-Hut tree), exact two-body orbits |
| `newtonic.rigid` | Rigid-body rotation and motion |
| `newtonic.charged` | Charged particles in electric and magnetic fields (Boris method) |
| `newtonic.contact` | Sphere, plane and box contacts, time of impact, broad phase |
| `newtonic.world` | Balls with bounce, friction, spin and stacking |
| `newtonic.shapes` | Contacts between boxes, capsules, balls and planes |
| `newtonic.solids` | Boxes, capsules and balls with friction, stacking, pins, hinges and rods |
| `newtonic.thermo` | Gas laws, entropy, Carnot limit, black-body radiation, molecular speeds, heat conduction |
| `newtonic.waves` | Waves on strings and rectangular membranes |
| `newtonic.kinetics` | Chemical reactions under the law of mass action |
| `newtonic.optics` | Refraction, thin films, lenses and gratings |
| `newtonic.quantum` | Bound states, tunnelling and wave packets in one dimension |
| `newtonic.relativity` | Boosts, relativistic motion, orbits and light near a mass |
| `newtonic.fluids` | Shock tubes, one-dimensional gas dynamics, normal shocks, pipe flow |
| `newtonic.agent` | The tool registry, argument checking and plans |

The library has no access to files, network, clock or random numbers, and the compiler enforces it.

## Use it as a library

Add the package to `package.blood`. Your package also needs a direct dependency on `math` if it
builds vectors itself.

```blood
deps: [
    Dep { name: "newtonic", source: .Git { url: "https://github.com/ayush-thakur02/newtonic", tag: "v0.1.0", path: "newtonic" }, caps: [] }
    Dep { name: "math", source: .Blood, caps: [] }
]
```

```blood
let start = newtonic.gravity.State { pos: math.DVec3.new(7.0e6, 0.0, 0.0), vel: math.DVec3.new(0.0, 7800.0, 1000.0) }
let later = newtonic.gravity.propagate(start, 3.986_004_418e14, 3600.0)?
```

[`examples/orbit`](examples/orbit/main.blood) solves one problem three ways and compares the answers.

## How far to trust it

[VALIDATION.md](docs/VALIDATION.md) lists what each module is compared with, the tolerance, and the
known limits. Some examples:

- Integrators are tested for their *order*, by measuring how the error falls as the step halves.
- A sliding ball ends up rolling at 5/7 of its speed, to 1 part in 10⁹.
- Planck's law, integrated numerically, gives back the Stefan-Boltzmann law to 1 part in 10⁹.

## Speed

Median time on one core of a 2.6 GHz Intel Xeon cloud machine, from `blood bench`:

| Benchmark | Time |
| --- | --- |
| Gravity, 1,000 bodies, one Verlet step (499,500 pairs) | 2.6 ms |
| Broad phase over 1,000 crowded boxes | 1.1 ms |
| 100 balls resting on a floor in contact, one step | 0.30 ms |
| Exact orbit propagation | 0.32 µs |
| Rigid-body step | 0.37 µs |

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Newtonic is under the [MIT license](LICENSE).

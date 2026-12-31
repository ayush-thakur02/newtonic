# Performance measurements for v0.3.0

Run from the repository root on a quiet machine. The saved measurements used
Blood 0.0.28, Debian 13 x86-64 and a guest reporting an AMD EPYC 9V74. The guest
reported nine logical CPUs. There was no CPU pinning. Neither test is a throughput
measurement across cores.

```sh
blood pkg fetch
blood --version
blood bench
blood build newtonic_cli.main -o dist/newtonic
python3 scripts/cli_bench.py
```

## Library loop

[The raw run](v0.3.0.txt) includes median and p95 nanoseconds per iteration and
peak process resident memory. The benchmark harness compiles at `-O3`.
See [the measured loops](../../bench/bench.blood) for setup and iteration boundaries.

- Gravity starts with equal masses at seeded positions in a unit cube. Total mass
  and G are 1. Initial velocity is zero. Plummer softening is 0.05. The Verlet
  step is 10⁻⁵ and Barnes–Hut uses a 0.5 opening angle. Doubling the particle
  count from 1,000 to 2,000 multiplied direct time by 3.97 and tree time by 2.73.
  Timing depends on clustering and tree traversal. The accuracy comparison in
  [validation](../VALIDATION.md) uses a separate Plummer cluster distribution.
- Broad phase searches candidate pairs of bounding boxes for radius-0.05 spheres
  in a unit cube. It excludes narrow-phase collision resolution.
- Stacking uses ten equal cubes at 1/240 s per step. The resting-ball scene uses
  100 balls at 1 ms per step. These workloads exercise different contact solvers.
- Rigid rotation uses a 1 ms step. Kepler propagation advances a two-body state
  by 9 scaled time units each iteration.

## CLI wall time

[The CLI script](../../scripts/cli_bench.py) times fresh processes using a monotonic
clock. It discards five warm-up calls per workload and records 100 successful
launches. p95 is the 95th sorted duration. Inputs are prepared before timing.
The script reads stdout and waits for exit before stopping the clock. It then
checks the final population. [Saved output](cli-v0.3.0.txt).

The one-state call evaluates a resonant drive of π rad/s at one second. The plan
samples 32 independent times from 1/32 s to 1 s. Dividing the total by 32 gives
an amortized figure for this plan. MCP clients have a different process lifetime.
Rerun the actual workload before choosing a batch size or timeout.

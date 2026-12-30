# Roadmap

Each item lists what must be true before it counts as done. Nothing here is implemented yet.

## 0.2: contact beyond spheres

**Oriented boxes and capsules**
- Contacts between boxes, capsules, spheres and planes, with up to four contact points for a face.
- A box on a slope stays put when `tan(angle) < friction` and slides at `g (sin - friction cos)` above.
- A ten-box stack is at rest after 10 s.

**Continuous collision for balls**
- `World.run` never lets two balls pass through each other, whatever `dt` is.
- A closing speed of 100 radii per step gives the same result as a step 1000 times shorter, to 1%.

**Joints**
- Distance and hinge constraints.
- A rigid pendulum's period matches `pendulum_period` to 0.1% at an amplitude of 2 rad.

## 0.3: scale

**Barnes-Hut gravity**
- Force error below 1% RMS against direct summation at an opening angle of 0.5.
- Faster than direct summation from 2,000 bodies, shown in `blood bench`.

**Parallel force evaluation**
- Results are bit-identical whatever the number of threads.

## 0.4: more physics

**Waves and fields**
- 1D and 2D wave equation, second-order convergence, and energy conserved to rounding in 1D.

**Charged particles**
- Boris integrator. The gyroradius matches `m v / (q B)`, and speed stays constant in a pure magnetic
  field to rounding.

**Stiff systems**
- An implicit solver that handles Robertson's problem to published accuracy.

## Integration

- WebAssembly build of `ichor.agent` for browsers.
- C ABI for `call`, `catalog` and `run_plan`.
- Prebuilt binaries for macOS and Linux arm64.

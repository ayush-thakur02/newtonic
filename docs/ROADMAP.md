# Roadmap

Each item lists what must be true before it counts as done. Nothing here is implemented yet.

## 0.2: contact beyond spheres

**Oriented boxes and capsules**
- Contacts between boxes, capsules, spheres and planes, with up to four contact points for a face.
- A box on a slope stays put when `tan(angle) < friction` and slides at `g (sin - friction cos)` above.
- A ten-box stack is at rest after 10 s.

**Joints**
- Distance and hinge constraints.
- A rigid pendulum's period matches `pendulum_period` to 0.1% at an amplitude of 2 rad.

## 0.3: scale

**Parallel force evaluation**
- Results are bit-identical whatever the number of threads.

## 0.4: more physics

**Stiff systems**
- An implicit solver that handles Robertson's problem to published accuracy.

## Integration

- WebAssembly build of `ichor.agent` for browsers.
- C ABI for `call`, `catalog` and `run_plan`.
- Prebuilt binaries for macOS and Linux arm64.

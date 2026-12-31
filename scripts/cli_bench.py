"""Time fresh CLI invocations including process start, JSON transport and exit."""
import json
import math
from pathlib import Path
from statistics import median
import subprocess
import sys
from time import perf_counter_ns

binary = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path("dist/newtonic").resolve()
args = dict(drive=math.pi, detuning=0, time=1)
plan = dict(steps=[dict(id=f"s{i}", tool="rabi_motion", args=dict(args, time=i/32)) for i in range(1, 33)])
print(subprocess.check_output([binary, "--version"], text=True).strip())
for command, data, count in [(["call", "rabi_motion"], args, 1), (["plan"], plan, 32)]:
    payload = json.dumps(data).encode()
    elapsed = []
    for i in range(105):
        start = perf_counter_ns()
        raw = subprocess.check_output([binary, *command], input=payload)
        stop = perf_counter_ns()
        result = json.loads(raw)
        last = result["s32"] if count == 32 else result
        if abs(last["z"] - 1) > 1e-7:
            raise ValueError("Unexpected final population")
        if i >= 5:
            elapsed.append((stop-start)/1e6)
    print(f"{count} state(s), 100 launches, median {median(elapsed):.4f} ms, p95 {sorted(elapsed)[94]:.4f} ms")

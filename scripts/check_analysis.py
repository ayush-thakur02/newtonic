"""Check all response examples with independent standard-library calculations."""
from math import asin, cos, exp, expm1, fsum, isclose, log, pi, sin, sqrt, tan
import json
from pathlib import Path
from statistics import correlation, mean, pstdev, quantiles
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
binary = Path(sys.argv[1]) if len(sys.argv) > 1 else root / "dist/newtonic"
catalog = json.loads(subprocess.check_output([binary, "catalog"]))
matrix = json.loads((root / "scripts/analysis.json").read_text())
h, k, c, gas = 6.62607015e-34, 1.380649e-23, 299792458, 8.31446261815324


def pendulum(x):
    # Arithmetic-geometric mean form of the complete elliptic integral.
    a, b = 1, cos(x / 2)
    for _ in range(8):
        a, b = (a + b) / 2, sqrt(a * b)
    return 2 * pi / (sqrt(9.81) * a)


# Fixed physical parameters from the examples. Keep these independent of the
# generated registry so a transposed parameter or wrong unit is observable.
w = sqrt(3.96)
curves = {
    "ringdown": lambda x: exp(-0.2*x) * (cos(w*x) + 0.2*sin(w*x)/w),
    "kepler": lambda x: 7e6*0.91/(1+0.3*cos(x)),
    "hertz": lambda x: 4e8*x**1.5/3,
    "planck": lambda x: 2*h*c*c/x**5/expm1(h*c/(5800*k*x)),
    "polarization": lambda x: (tan(x-asin(sin(x)/1.5))/tan(x+asin(sin(x)/1.5)))**2 if x else 0.04,
    "cascade": lambda x: 2*(exp(-x)-exp(-2*x)),
    "well": lambda x: 1e9*(1-cos(2*pi*x/1e-9)),
    "clock": lambda x: sqrt(1-4e30*6.67430e-11/(c*c*x)),
    "shock": lambda x: (6*x*x/(x*x+5))**3.5 * (6/(7*x*x-1))**2.5,
    "resonator": lambda x: 1000/(100+(2*pi*x*0.01-1e5/(2*pi*x))**2),
    "beam": lambda x: x*x*(3-x)/600,
    "sound": lambda x: sqrt(1.2*343/(4*pi))/x,
    "absorption": lambda x: exp(-x),
    "libration": pendulum,
    "rabi": lambda x: 0.4*(1-cos(sqrt(5)*x)),
    "hill": lambda x: 100*cos(0.001*x),
    "memory": lambda x: 1-exp(-x),
    "monoanion": lambda x: 1/(1+10**(3-x)+10**(x-8)),
    "mixing": lambda x: 300*gas*(x*log(x)+(1-x)*log(1-x))+1000*x*(1-x),
    "dimer": lambda x: 1/sqrt(1+8*x),
    "coverage": lambda x: x/(1+x),
    "doppler": lambda x: exp(-4.65e-26*(x*c/5e14)**2/(600*k)),
    "einstein": lambda x: gas*(h*1e13/(k*x))**2*exp(h*1e13/(k*x))/expm1(h*1e13/(k*x))**2,
    "forster": lambda x: 1/(1+(x/5e-9)**6),
    "mayo": lambda x: (x-0.5*x*x)/(0.25+1.5*x-1.25*x*x),
}


def check(name, field, actual, expected, scale, tolerance=1e-10):
    if not isclose(actual, expected, abs_tol=tolerance * scale, rel_tol=tolerance):
        raise ValueError((name, field, actual, expected))


def verify(tool, f, method):
    name, a = tool["name"], tool["example"]
    r = json.loads(subprocess.check_output([binary, "call", name, json.dumps(a)]))
    lo, hi = a["lower"], a["upper"]
    span = hi - lo
    y = [f(lo + span*i/64) for i in range(65)]
    scale = max(map(abs, y))

    def expect(field, expected, unit=scale, tol=1e-10):
        check(name, field, r[field], expected, unit, tol)

    if method == "threshold":
        check(name, "crossing", f(r["coordinate"]), a["target"], scale)
        expect("residual", 0)
    elif method == "peak":
        expect("maximum", f(r["coordinate"]))
        if r["maximum"] + scale*1e-10 < max(y):
            raise ValueError(name)
    elif method == "sensitivity":
        # Three-point stencil at a finer spacing than the five-point kernel.
        mid, step = (lo + hi)/2, span/8192
        left, right = f(mid-step), f(mid+step)
        expect("gradient", (right-left)/(2*step), scale/span, 1e-4)
        expect("curvature", (right+left-2*f(mid))/step**2, scale/span**2, 1e-4)
    elif method == "integral":
        n = 4096
        total = fsum((4 if i % 2 else 2)*f(lo+span*i/n) for i in range(1, n))
        expect("integral", span*(total+y[0]+y[-1])/(3*n), span*scale, 1e-6)
    elif method == "interpolation":
        u = a["fraction"]
        nodes = [(1+cos(i*pi/8))/2 for i in range(9)]
        terms = [(-1)**i*(0.5 if i in (0, 8) else 1)/(u-t) for i, t in enumerate(nodes)]
        expect("estimate", fsum(b*f(lo+t*span) for b, t in zip(terms, nodes))/fsum(terms))
        expect("residual", f(lo+span*u)-r["estimate"])
    elif method == "harmonic":
        for field, func in [("sine", sin), ("cosine", cos)]:
            expect(field, fsum(y[i]*func(a["bin"]*pi*i/32) for i in range(64))/32)
    elif method == "calibration":
        obs = a["observations"]
        x = [f(lo+span*i/(len(obs)-1)) for i in range(len(obs))]
        mx, my = mean(x), mean(obs)
        gain = fsum((u-mx)*(v-my) for u, v in zip(x, obs))/fsum((u-mx)**2 for u in x)
        expect("gain", gain, abs(gain))
        expect("offset", my-gain*mx, max(map(abs, obs)))
    elif method == "autocorrelation":
        lag = a["lag"]
        expect("correlation", correlation(y[:-lag], y[lag:]), 1)
    elif method == "quartiles":
        for field, q in zip(("lower_quartile", "median", "upper_quartile"), quantiles(y, method="inclusive")):
            expect(field, q)
    elif method == "moments":
        expect("mean", mean(y))
        expect("deviation", pstdev(y))
    else:
        raise ValueError(name)


by_name = {t["name"]: t for t in catalog}
if set(curves) != set(matrix["models"]):
    raise ValueError("Update reference equations for the model matrix")
for prefix, curve in curves.items():
    for suffix in matrix["methods"]:
        verify(by_name[prefix + "_" + suffix], curve, suffix)
print(f'{len(curves)} models × {len(matrix["methods"])} methods passed')

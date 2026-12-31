"""Validate the public catalog and create a portable example bundle."""
import json
from pathlib import Path
import subprocess
import sys
import zipfile

root = Path(__file__).resolve().parents[1]
binary = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else root / "dist/newtonic"


def run(*args, data=None):
    return subprocess.check_output([binary, *args], input=data, text=True, timeout=60)


version = run("--version").strip().split()[1]
catalog = json.loads(run("catalog"))
papers = json.loads((root / "docs/research/sources.json").read_text())
for tool in catalog:
    if json.loads(run("cite", tool["name"])) != papers[tool["name"]]["paper"]:
        raise ValueError("Citation mismatch for " + tool["name"])
    result = json.loads(run("call", tool["name"], data=json.dumps(tool["example"])))
    if set(result) != set(tool["output_schema"]["properties"]):
        raise ValueError(tool["name"])

plans = sorted((root / "examples/plans").glob("*.json"))
for path in plans:
    result = json.loads(run("plan", path))
    if path.stem == "rotor_restart" and result["restart"] != result["whole"]:
        raise ValueError("Split rotor run differs from uninterrupted run")
    if set(result) != {step["id"] for step in json.loads(path.read_text())["steps"]}:
        raise ValueError(path.name)

target = root / "dist" / f"newtonic-{version}-starter.zip"
target.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as bundle:
    bundle.writestr("catalog.json", json.dumps(catalog, indent=2, ensure_ascii=False) + "\n")
    for path in plans + [root / "LICENSE", root / "docs/AGENTS_GUIDE.md",
                         root / "docs/SIMULATIONS.md",
                         root / "docs/research/README.md", root / "docs/research/sources.json",
                         root / "docs/ANALYSIS.md", root / "docs/VALIDATION.md", root / "examples/README.md"]:
        bundle.write(path, path.relative_to(root))
    bundle.writestr("START.md", f"""# Newtonic {version}

Use the matching Newtonic {version} CLI from the release or build from the same tag.
With newtonic on PATH, run these commands from the extracted directory.

```sh
newtonic --version
newtonic cite rabi_motion
newtonic call carnot '{{"hot":500,"cold":300}}'
newtonic plan examples/plans/rabi_cycle.json
```

Expect an efficiency of 0.4. The cycle ends near z = -1.
See [example plans](examples/README.md) and [agent guide](docs/AGENTS_GUIDE.md).
The catalog contains the argument schemas, output schemas and examples for all {len(catalog)} tools.
""")
print(f"{len(catalog)} examples and {len(plans)} plans passed. Wrote {target.name}")

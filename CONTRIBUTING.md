# Contributing

Bug reports, corrections and new physics are welcome. For anything larger than a fix, open an issue
first so we can agree on the acceptance criteria.

## Set up

Install [Blood](https://github.com/anomalyco/blood) and Clang 16 or later. `workspace.blood` pins the
compiler version.

```sh
blood pkg fetch
blood check && blood lint && blood test
blood bench
blood build newtonic_cli.main -o dist/newtonic
```

## The rule for physics

**Compare every result with something other than itself.** A test that records today's output proves
nothing. Use, in order of preference:

1. an exact solution,
2. a conservation law or symmetry,
3. an independent method, such as `newtonic.ode` against a closed form,
4. a published value, with its source.

Test a numerical method for its *order*: halve the step and check how the error falls. Before raising
a tolerance to make a test pass, find out where the error comes from and say so beside the number.

Then break your code on purpose, for example by changing a coefficient, and check that a test fails.

## Conventions

- SI units, radians and absolute temperatures. Name the unit in the doc comment.
- Library functions refuse bad input with `newtonic.Error`, and never return NaN or infinity.
- The `newtonic` package keeps `caps: []`: no files, clock, network or random source. Take a seed or
  a time as an argument.
- Use `math` for vectors, matrices and quaternions.

## Adding a tool for agents

Add one row to `newtonic/agent/tools.blood`: name, description, parameters, outputs, a working example
and the function to run. The schemas, the command line and the MCP server pick it up. Tests run the
example and check that the outputs match the row.

## Pull requests

Branch from `main` (`feature/...`, `fix/...` or `docs/...`), keep commits focused, explain *why* in
the message, and add user-visible changes to `CHANGELOG.md`. CI must pass. Only the maintainer
merges.

The README's pictures come from the engine. If a change alters them, run
`python3 docs/images/make.py` after building the command.

## Releases

1. Move the changelog's `Unreleased` section under the new version.
2. Set the version in `newtonic/package.blood`, `apps/newtonic_cli/package.blood` and `VERSION` in
   `apps/newtonic_cli/main.blood`.
3. Merge, then tag `main` with `vX.Y.Z`. The release workflow builds and publishes the binary, and
   stops if the tag and the binary disagree.

After the tag workflow publishes the binary, verify its checksum. From the matching checkout,
run `python3 scripts/starter.py /path/to/extracted/newtonic` to exercise every catalog example
and plan against the release binary. Attach the resulting starter ZIP and its separate
SHA-256 checksum to the release. Check the versioned README links and installation commands.

## Research citations

Add the paper's Crossref metadata and scope to `docs/research/sources.json`. Link the original
publication by DOI. Use `model`, `method` or `related study` to describe its role. Run
`python3 scripts/references.py` and commit both outputs. Verify with
`python3 scripts/references.py --check` and `blood test`. The starter builder also checks each citation against the index. Keep validation tests independent.

### Response analyses

Edit the model and method matrix in `scripts/analysis.json`. Keep the parameter
order aligned with `newtonic/agent/analysis/models.blood`. The numerical routines
live in `methods.blood`. Cite the numerical paper and identify the scope of the
domain paper. Build the registry before rendering the research index.

```sh
python3 scripts/analysis.py
python3 scripts/references.py
python3 scripts/analysis.py --check
python3 scripts/references.py --check
blood check
blood lint
blood test
```

Avoid hand edits to the generated registry and bibliography. Update the category
table, the response guide and numerical regression tests together.

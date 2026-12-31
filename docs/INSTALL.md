# Install Newtonic 0.3.0

Use the [quick start](../README.md#quick-start) for a verified Linux x86-64 download or
a pinned source build. The binary includes MCP support. You do not need Blood at runtime.

## Choose a path

| Environment | Recommended starting point |
| --- | --- |
| Linux x86-64 with a compatible glibc | Download the archive and checksum file from [v0.3.0](https://github.com/ayush-thakur02/newtonic-blood/releases/tag/v0.3.0) |
| Other platforms | Try the source build where Blood 0.0.28 and Clang 16 or newer are available. This release has no prebuilt package for them. |
| Blood library consumer | See [library usage](../README.md#as-a-library) and commit your dependency lockfile |

To keep a user-local executable, run these commands from the extracted directory.
Use the printed absolute path as the MCP command and supply `mcp` as its only argument.

```sh
mkdir -p "$HOME/.local/bin"
install -m 755 ./newtonic "$HOME/.local/bin/newtonic"
"$HOME/.local/bin/newtonic" --version
printf '%s\n' "$HOME/.local/bin/newtonic"
```

## Run a plan

The repository's [examples](../examples/plans) are included in the release source archive.
To try one without a checkout, use the installed binary and fetch the versioned JSON.

```sh
curl -fsSL https://raw.githubusercontent.com/ayush-thakur02/newtonic-blood/v0.3.0/examples/plans/rabi_cycle.json -o rabi_cycle.json
"$HOME/.local/bin/newtonic" plan rabi_cycle.json
```

The final population difference should be close to −1. See the [agent guide](AGENTS_GUIDE.md)
for units, JSON references and errors.

## Troubleshooting

- **Checksum fails** — stop before extraction and download both assets from the same release.
- **Exec format error** — check `uname -m`. The binary targets x86-64 Linux.
- **GLIBC version missing** — build from source on the target system.
- **MCP appears idle** — the server waits for a client on standard input. Use `list` or
  `describe carnot` for a terminal check.
- **Unknown tool** — check `--version` and `list` on the exact executable configured in the client.

Keep an external timeout when serving untrusted requests. Read [security notes](../SECURITY.md)
and [model limitations](VALIDATION.md#known-limits) before deploying.

## Verify the starter kit

The starter kit contains the catalog, publication metadata, guides and 12 plans.
It requires the separately distributed CLI. From an empty directory, use the same
release for both downloads.

```sh
url=https://github.com/ayush-thakur02/newtonic-blood/releases/download/v0.3.0
kit=newtonic-0.3.0-starter.zip
curl -fLO "$url/$kit"
curl -fLO "$url/$kit.sha256"
sha256sum -c "$kit.sha256" && unzip "$kit" -d starter
newtonic plan starter/examples/plans/rotor_restart.json
```

Check that `restart` and `whole` agree. Both paths apply fifty kicks.

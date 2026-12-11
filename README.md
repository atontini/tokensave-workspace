# TokenSave Workspace

Optional development and integration checkout for the TokenSave ecosystem. Each component retains its own repository, issues, CI and release process.

## Getting started

Install Git, Rust 1.100.1 or newer (use the latest stable release and respect component toolchain files), Python 3 and the native build prerequisites documented by each component.

The current development baseline is Rust 1.100.1 (`20ddd0171`, 2026-11-25). Update the stable toolchain with `rustup update stable` and verify it with `rustc --version`.

```sh
git clone --recurse-submodules https://github.com/tokensave-dev/tokensave-workspace.git
cd tokensave-workspace
git submodule update --init --recursive
```

| Directory | Purpose |
| --- | --- |
| [cli](https://github.com/tokensave-dev/tokensave-cli) | CLI and distribution |
| [core](https://github.com/tokensave-dev/tokensave-core) | Indexing and graph engine |
| [mcp](https://github.com/tokensave-dev/tokensave-mcp) | MCP server and agent hooks |
| [plugins](https://github.com/tokensave-dev/tokensave-plugins) | Agent integrations |
| [benchmarks](https://github.com/tokensave-dev/tokensave-benchmarks) | Evaluation and benchmarks |

## Local integration checks

From the workspace root:

```sh
python3 scripts/check.py
```

The check resolves CLI and MCP dependencies with local core/MCP overrides, verifies Cargo actually selected the local crates and runs cargo check for both hosts. It does not publish packages or replace the component release workflows. Cargo may update component lockfiles locally because the source changes from registry to path; do not commit those incidental changes. Use each repository's own test instructions for full test suites. CI also builds the locally patched CLI (`python3 scripts/check.py --build-cli`) and runs the Claude Code plugin contract and smoke tests with that binary on PATH, plus the shared Node.js packaging tests. Agent validation may skip when the agent CLI is absent. Native plugin tests and benchmark runner tests execute in separate jobs using their own published dependency pins; benchmark Python infrastructure tests and the runner's `info` smoke command also run. These are correctness checks, not performance measurements or signed-in agent sessions.

### Dependency alignment

At the initial workspace pins, CLI uses core 0.1.8 and MCP 0.2.5; the native plugin pins core 0.1.3 and MCP 0.1.1, and benchmarks pin core 0.1.5 and MCP 0.2.1. Local overrides cannot satisfy these older exact constraints. Align the consumer manifests and lockfiles in their respective repositories, verify API compatibility, and then advance workspace pins before enabling local Rust overrides for those consumers. Do not silently substitute registry dependencies in a local integration check.

We deliberately avoid a top-level Cargo workspace: the component manifests own their profiles, lockfiles and libsql patches. Exact dependency version pins must match local crate versions before integration can succeed.

## Contributing

Submodules are checked out at pinned commits, normally in detached HEAD state. Create a branch inside the component before editing, open a PR in that component, and update the workspace pin only after the component commit is available upstream.

```sh
git -C core switch -c feat/my-change
# Work and open a PR in tokensave-core.
# After merge, from the workspace:
git submodule update --remote core
git add core
git commit -m "Update core integration pin"
```

Review pin changes in a workspace PR. Do not automatically advance all pins or commit credentials. Single-component contributors can clone that repository directly.

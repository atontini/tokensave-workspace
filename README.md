# TokenSave Workspace

Optional development and integration checkout for the TokenSave ecosystem. Each component retains its own repository, issues, CI and release process.

## Getting started

Install Git, Rust 1.95 or newer (respect component toolchain files), Python 3 and the native build prerequisites documented by each component.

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

The check resolves CLI and MCP dependencies with local core/MCP overrides, verifies Cargo actually selected the local crates and runs cargo check for both hosts. It does not publish packages or replace the component release workflows. Cargo may update component lockfiles locally because the source changes from registry to path; do not commit those incidental changes. Use each repository's own test instructions for full test suites. Plugin and benchmark execution is not yet automated here.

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

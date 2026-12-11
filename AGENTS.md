# Agent instructions

## Conventional Commits

All commits created by agents in this workspace and its component repositories must follow the [Conventional Commits 1.0.0 specification](https://www.conventionalcommits.org/en/v1.0.0/).

Use the format `type(scope): description`, with an optional scope. Choose the appropriate type (`feat`, `fix`, `docs`, `refactor`, `perf`, `test`, `build`, `ci`, `chore` or `revert`). Write a concise, imperative description. Indicate breaking changes with `!` or a `BREAKING CHANGE:` footer.

Examples:

- `feat(cli): add indexing options`
- `fix(core): handle invalid paths`
- `docs: update agent instructions`
- `chore(workspace): update core submodule pin`

Respect any additional component-specific contribution requirements. Do not rewrite existing commit history solely to enforce this convention.

## Rust toolchain

Use the latest stable Rust toolchain for development, compilation, tests and linting. Verify the installed version with `rustc --version` before running Rust checks and update with `rustup update stable` when necessary. The current documented development baseline is Rust 1.100.1.

Respect explicit component toolchain pins and CI compatibility checks. If a pin prevents using the latest stable release, report the discrepancy rather than silently changing the pin or using nightly. Keep the workspace README aligned with the verified development baseline.

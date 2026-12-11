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

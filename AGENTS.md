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

## Submodule pins

Start workspace work from the recorded submodule revisions. Do not automatically advance submodules to their latest commits. Update only the pins required for the task, after the target commits are available upstream, and review those pin changes in a workspace PR.

## Upstream source dependencies

For development and integration testing in this workspace, you may use source from a component's upstream repository in place of its published crates.io package, including fixes that have merged ahead of a crate release. Use the component's submodule checkout with a workspace-local Cargo override. For CLI and MCP integration, run `python3 scripts/check.py` to apply the local overrides and verify that Cargo resolved them.

Keep local overrides and any lockfile changes caused by switching dependency sources out of component commits. Component release builds follow their own dependency and publishing rules.

## New language grammar support

1. Define a minimum viable scope before implementation. Pick the language's most common constructs that matter to TokenSave's code graph. Start with named declarations, calls or references to them, and imports or equivalent cross-file links where the language has them. Record the supported constructs and known gaps in the PR.
2. Verify that scope with small, representative fixtures through the normal indexing path. Assert the expected symbols and the exact targets of resolved references. Include a reference that should stay unresolved to catch false matches. Every in-scope case must pass.
3. Before marking the language implemented, run a repeatable indexing benchmark on a pinned, representative sample of that language using a build that includes the proposed grammar. Reuse the `tokensave-benchmarks` runner and follow its reproducibility rules. Report the sample revision, build revision and features, exact command, run count, indexing time, and any failures in the PR.

Once the fixtures pass and the benchmark run succeeds, describe support in terms of the verified scope. Until then, report it as experimental or incomplete.

## Rust toolchain

Use the latest stable Rust toolchain for development, compilation, tests and linting. Verify the installed version with `rustc --version` before running Rust checks and update with `rustup update stable` when necessary. The current documented development baseline is Rust 1.100.1.

Respect explicit component toolchain pins and CI compatibility checks. If a pin prevents using the latest stable release, report the discrepancy rather than silently changing the pin or using nightly. Keep the workspace README aligned with the verified development baseline.

## Rust style guide

If this repository adds or modifies first-party Rust code, follow [Google's Rust Style Guide](https://google.github.io/styleguide/rustguide.html)
for new and modified first-party Rust code on `main`, including tests, examples,
benchmarks, build scripts, and tools. Generated and vendored sources and
submodule contents follow their own upstream rules. This adoption changes the
guidance for future changes. Keep any audit or cleanup of existing code in
separate, behavior-preserving pull requests, split by module.

Apply the documented repository rules, crate lint settings, and exceptions
below first. Then apply Google's guide, the official
[Rust Style Guide](https://doc.rust-lang.org/style-guide/) and
[Rust API Guidelines](https://rust-lang.github.io/api-guidelines/), and the
repository toolchain's default `rustfmt` behavior, in that order. Skip
Chrome, Chromium, Android, and Fuchsia-specific rules. Treat API design guidance
as a strong recommendation for application internals and apply it in full to
public library APIs.

### Rust style checks

Run the repository's Rust formatting and lint checks when changing Rust code.
From a Cargo workspace, use `cargo fmt --all -- --check` and the repository's
Clippy command and feature set. Use the rustfmt default width target of 100
columns. Apply one module per `use` statement and lowercase hexadecimal
literals by hand where stable rustfmt cannot enforce them.

Review these rules in changed Rust code.

- **Imports.** Import types and use unqualified names unless they are
  ambiguous. Call free functions through their module, such as `mem::take`.
  Prefer a function-local import for a trait used once. Reserve glob imports
  for inline modules using `super::*`, code focused on an enum using
  `Enum::*`, and intentional public module re-exports.
- **Modules.** Name files after their primary item. Keep non-leaf modules
  focused on declarations, re-exports, and a small amount of glue code.
- **Ownership and concurrency.** Borrow when practical. Use `Rc` or `Arc`
  when ownership is genuinely shared. `Arc` is appropriate for state shared
  across tasks or threads. Use async code and worker threads where the
  architecture calls for them.
- **Errors.** Use pattern matching, `?`, `let ... else`, or typed errors in
  library code. Report broken invariants through `Result` or `Option` and
  avoid `unwrap` and `expect`. Where local lint settings permit them in
  separate test crates or binary entry points, prefer `expect` with a
  message stating the invariant. Inline tests inherit their crate lints.
  Use `catch_unwind` only with a documented defense-in-depth justification
  accepted in review.
- **APIs.** Prefer clear types such as enums for ambiguous booleans, named
  fields for longer-lived tuples, and newtypes for values easily confused.
  Prefer standard traits and derive implementations where possible.
- **Naming.** Use `new`, `try_new`, and `from_*` constructors,
  `as_`, `to_`, and `into_` conversions, and conventional getter, setter,
  and take methods. Use `Ext` for extension traits, descriptive lifetimes,
  and names that avoid project-specific abbreviations.
- **Implementation.** Use pattern matching in place of checking and then
  unwrapping. Make types explicit when inference hides the meaning. Prefer
  a `for` loop to a complex combinator chain or `for_each`, and keep loop
  headers simple. Use `format!` or `write!` to build strings and add
  context to non-obvious assertions.
- **Documentation and safety.** Use `///` for public items and `//!` for
  module docs. Explain behavior that the code alone leaves unclear. Use
  `unsafe` only when safe Rust cannot express the operation and explain its
  justification and invariants in a `// SAFETY:` comment.
- **Macros and literals.** Prefer functions, types, and traits to macros,
  and declarative macros to procedural ones. Name meaningful numeric values
  and repeated strings, or document why an inline literal is suitable.

Document deviations at the use site with `#[allow(lint, reason = "...")]`
or a nearby comment and call them out in the pull request for review. Review
upstream guide revisions in a dedicated documentation pull request that
identifies the revision and the rules that changed.

This guidance follows the
[CLI adoption](https://github.com/tokensave-dev/tokensave-cli/pull/868).

## Organization-wide GitHub issue label colors

When creating, applying or maintaining issue labels in any `tokensave-dev`
repository, use the same label names and colors throughout the organization.

| Canonical label | Color (hex) | Meaning |
| --- | --- | --- |
| `P0-critical` | `#8B0000` | Critical, release-blocking or urgent |
| `P1-high` | `#B60205` | High priority |
| `P2-medium` | `#FBCA04` | Medium priority |
| `P3-low` | `#0E8A16` | Low priority |
| `pending-verification` | `#BFD4F2` | Awaiting reporter feedback or reproduction |

- Apply one canonical priority label to each open issue based on evidence,
  impact and urgency. Keep type and topic labels (such as `bug`,
  `enhancement`, `performance`, `database` and `testing`) separate.
- Check existing label names and hex colors before applying or creating them.
  If a shared label is missing, create it with its standardized color instead
  of allowing GitHub to create a gray label implicitly. If its color differs,
  correct the existing label in place; preserve descriptions and assignments.
- Treat `P0` and `priority: medium` as legacy names: if present, use the matching
  P0 and P2 colors respectively. Prefer the canonical names for new work.
- For other shared labels, match the existing `tokensave-cli` label of the
  same name. Preserve repository-specific labels, existing issue status and
  unrelated metadata. Never delete or rename labels solely to change a color.
- If the integration cannot edit label definitions, report the discrepancy
  and request an authorized GitHub CLI/API or UI action rather than marking it
  as fixed.

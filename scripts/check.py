"""Check CLI/MCP against pinned local Rust components without editing manifests."""
import argparse
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
PATCHES = {"tokensave-core": ROOT / "core", "tokensave-mcp": ROOT / "mcp"}
LITE_GRAMMAR_CRATE = "tokensave-lite-treesitters"


def lite_grammar_version(checkout):
    manifest = checkout / "Cargo.toml"
    if not manifest.is_file():
        raise SystemExit(f"No Cargo.toml found in Lite grammar checkout: {checkout}")
    raw = subprocess.check_output(
        ["cargo", "metadata", "--format-version", "1", "--no-deps"], cwd=checkout
    )
    for package in json.loads(raw)["packages"]:
        if (
            package["name"] == LITE_GRAMMAR_CRATE
            and Path(package["manifest_path"]).resolve() == manifest.resolve()
        ):
            return package["version"]
    raise SystemExit(f"{manifest} must define the {LITE_GRAMMAR_CRATE} package")


def run(build_cli=False, lite_grammars=None):
    if lite_grammars is not None:
        lite_grammars = lite_grammars.resolve()
        grammar_version = lite_grammar_version(lite_grammars)

    for name in ("mcp", "cli"):
        cwd = ROOT / name
        expected = {"tokensave-core": PATCHES["tokensave-core"]}
        if name == "cli":
            expected["tokensave-mcp"] = PATCHES["tokensave-mcp"]
        if lite_grammars is not None:
            expected[LITE_GRAMMAR_CRATE] = lite_grammars
        options = []
        for crate, path in expected.items():
            options += ["--config", f"patch.crates-io.{crate}.path={json.dumps(path.as_posix())}"]
        if lite_grammars is not None:
            # The consumer lockfile can prefer an older compatible registry version.
            subprocess.run(
                [
                    "cargo", "update", "--package", LITE_GRAMMAR_CRATE,
                    "--precise", grammar_version, *options,
                ],
                cwd=cwd,
                check=True,
            )
        raw = subprocess.check_output(
            ["cargo", "metadata", "--format-version", "1", *options], cwd=cwd
        )
        packages = json.loads(raw)["packages"]
        for crate, path in expected.items():
            matches = [p for p in packages if p["name"] == crate]
            if not matches or any(Path(p["manifest_path"]).resolve() != (path / "Cargo.toml").resolve() for p in matches):
                raise SystemExit(f"{name}: {crate} did not resolve exclusively to the local checkout")
        subprocess.run(["cargo", "check", "--all-targets", *options], cwd=cwd, check=True)
        if name == "cli" and build_cli:
            subprocess.run(["cargo", "build", "--bin", "tokensave", *options], cwd=cwd, check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--build-cli", action="store_true")
    parser.add_argument(
        "--lite-grammars", type=Path, metavar="CHECKOUT",
        help="check both hosts with this local tokensave-lite-treesitters checkout",
    )
    args = parser.parse_args()
    run(args.build_cli, args.lite_grammars)

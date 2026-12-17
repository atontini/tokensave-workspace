"""Check CLI/MCP against pinned local Rust components without editing manifests."""
import argparse
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
PATCHES = {"tokensave-core": ROOT / "core", "tokensave-mcp": ROOT / "mcp"}

def run(build_cli=False):
    for name in ("mcp", "cli"):
        cwd = ROOT / name
        expected = {"tokensave-core": PATCHES["tokensave-core"]}
        if name == "cli":
            expected["tokensave-mcp"] = PATCHES["tokensave-mcp"]
        options = []
        for crate, path in expected.items():
            options += ["--config", f"patch.crates-io.{crate}.path={json.dumps(path.as_posix())}"]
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
    run(parser.parse_args().build_cli)

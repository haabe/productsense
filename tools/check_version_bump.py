"""Fail when shipped plugin files changed but plugin.json's version did not.

Claude Code caches an installed plugin per version and /plugin update only fetches again when
the version changes, so a change shipped under an old version never reaches anyone.

Each release is tagged v<version>. If that tag already exists and any shipped path differs from
it, the version must be bumped. Usage:
  python3 tools/check_version_bump.py           # compare the working tree's index (pre-commit)
  python3 tools/check_version_bump.py --head    # compare HEAD (CI)
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SHIPPED = [".claude-plugin", "skills", "agents", "hooks", "shared", "evals", "AGENTS.md"]


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)


def main():
    version = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))["version"]
    tag = f"v{version}"
    if git("rev-parse", "-q", "--verify", f"refs/tags/{tag}").returncode != 0:
        print(f"version {version} is new (no tag {tag} yet)")
        return 0
    target = ["HEAD"] if "--head" in sys.argv else ["--cached"]
    diff = git("diff", "--name-only", tag, *target, "--", *SHIPPED).stdout.split()
    if diff:
        print(f"Shipped files changed since {tag}, but plugin.json still says {version}.", file=sys.stderr)
        print("Installed copies are cached per version, so users would never get these changes.", file=sys.stderr)
        print("Bump the version in .claude-plugin/plugin.json (and README, skill metadata). Changed:", file=sys.stderr)
        for path in diff:
            print(f"  {path}", file=sys.stderr)
        return 1
    print(f"no shipped changes since {tag}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

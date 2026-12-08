#!/usr/bin/env bash
# Reproduce the local-only corpus in raw/ from data/upstream-sources.json at the
# exact pinned commits.
#
# raw/ is untrusted third-party text. Every checkout is pinned to a commit SHA so a
# force-push or a compromised upstream cannot silently change what an agent reads.
# Idempotent: an existing checkout at the wrong commit is reported, never rewritten.
set -euo pipefail
cd "$(dirname "$0")/.."
root="$(pwd)"
mkdir -p raw
python - "$root" <<'PY'
import json, subprocess, sys
from pathlib import Path

root = Path(sys.argv[1])
lock = json.loads((root / "data/upstream-sources.json").read_text(encoding="utf-8"))
problems = []

for repo in lock["repos"]:
    dest = root / "raw" / repo["path"]
    want = repo["commit"]
    if dest.exists():
        have = subprocess.run(
            ["git", "-C", str(dest), "rev-parse", "HEAD"],
            capture_output=True, text=True, check=False,
        ).stdout.strip()
        if have == want:
            print(f"ok    {repo['path']} {want[:12]}")
        else:
            problems.append(f"{repo['path']}: at {have[:12] or 'unknown'}, lock says {want[:12]}")
        continue

    dest.mkdir(parents=True)
    subprocess.run(["git", "-C", str(dest), "init", "-q"], check=True)
    subprocess.run(["git", "-C", str(dest), "remote", "add", "origin", repo["url"]], check=True)
    subprocess.run(["git", "-C", str(dest), "fetch", "-q", "--depth", "1", "origin", want], check=True)
    subprocess.run(["git", "-C", str(dest), "checkout", "-q", want], check=True)
    print(f"fetch {repo['path']} {want[:12]}")

if problems:
    print("\nmismatched checkouts (left untouched):", file=sys.stderr)
    for line in problems:
        print(f"  {line}", file=sys.stderr)
    raise SystemExit(1)
PY

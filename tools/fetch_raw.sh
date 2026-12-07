#!/usr/bin/env bash
# Reproduce raw/ from raw/SOURCES.lock.json. Idempotent; skips existing checkouts.
set -euo pipefail
cd "$(dirname "$0")/.."
root="$(pwd)"
mkdir -p raw
python - "$root" <<'PY'
import json, subprocess, sys
from pathlib import Path

root = Path(sys.argv[1])
lock = json.loads((root / "raw/SOURCES.lock.json").read_text(encoding="utf-8"))
for repo in lock["repos"]:
    dest = root / "raw" / repo["path"]
    if dest.exists():
        print(f"skip {repo['path']}")
        continue
    subprocess.run(["git", "clone", "--depth", "1", "-q", repo["url"], str(dest)], check=True)
    print(f"cloned {repo['path']}")
PY

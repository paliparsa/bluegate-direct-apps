#!/usr/bin/env python3
"""Validate source/*.txt package lists and regenerate dist/*.json."""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
PKG = re.compile(r"^[A-Za-z][A-Za-z0-9_]*(\.[A-Za-z0-9_]+)+$")
ok = True
for src in sorted((ROOT / "source").glob("*.txt")):
    region = src.stem
    apps = [l.strip() for l in src.read_text().splitlines() if l.strip()]
    bad = [a for a in apps if not PKG.match(a)]
    dup = sorted({a for a in apps if apps.count(a) > 1})
    if bad or dup or not apps:
        ok = False
        print(f"{region}: bad={bad} duplicates={dup} count={len(apps)}", file=sys.stderr)
        continue
    out = {"country": region, "apps": sorted(set(apps))}
    (ROOT / "dist").mkdir(exist_ok=True)
    (ROOT / "dist" / f"{region}.json").write_text(json.dumps(out, indent=1) + "\n")
    print(f"{region}: {len(out['apps'])} apps")
sys.exit(0 if ok else 1)

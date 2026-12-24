#!/usr/bin/env python3
"""Refreshes commits.svg ("My commits, as a city") with your real GitHub contribution data.

It re-uses build_skyline() from build.py (same layout as before) and applies the Cobalt Chrome
theme + starfield, exactly like build.py does. build.py itself is NOT modified.

Run:  python3 update_commits.py            (live)
      python3 update_commits.py --offline  (uses the cached activity-data.json - for testing)
"""
import importlib.util, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OFFLINE = "--offline" in sys.argv
sys.argv = ["build.py"] + (["--offline"] if OFFLINE else [])      # build.py reads sys.argv at import time
spec = importlib.util.spec_from_file_location("build", os.path.join(HERE, "build.py"))
b = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b)

svg = b.build_skyline()
if not svg:
    sys.exit("commits.svg NOT updated: no contribution data (live fetch failed and no cache)")
svg = b.apply_theme("commits.svg", svg, recolor=False)
out = os.path.join(HERE, "commits.svg")
with open(out, "w", encoding="utf-8") as f:
    f.write(svg)
print(f"wrote commits.svg  {len(svg) / 1024:.0f} KB")

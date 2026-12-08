"""Run the deterministic million-commit smoke benchmark used in docs."""
from __future__ import annotations
import argparse, time
from gitgalaxy.analysis.models import assign_commits_to_releases, star_radius

parser = argparse.ArgumentParser()
parser.add_argument("--count", type=int, default=1_000_000)
args = parser.parse_args()
started = time.perf_counter()
commits = [f"synthetic-{i}" for i in range(args.count)]
result = assign_commits_to_releases(commits, [], {})
elapsed = time.perf_counter() - started
assert len(result["unreleased"]) == args.count
assert star_radius(args.count) == star_radius(args.count)
print(f"synthetic_commits={args.count} elapsed_seconds={elapsed:.3f} assigned={sum(len(g['commits']) for g in result['releases'])} unreleased={len(result['unreleased'])}")

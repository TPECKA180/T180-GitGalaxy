# Test report

## Automated

- `python -m pytest -q`: 13 passed.
- `python -m compileall -q src tools`: passed.
- Site JavaScript `node --check`: passed.
- All six theme SVGs and the static fallback parse as XML; output generation is deterministic.
- `git diff --check`: passed.

## Visual

- Real TPECKA180 snapshot: 6 public non-fork repositories, 347 unique default-branch commits, 20 releases, 104 release assignments, 243 unreleased commits.
- Inspected generated SVG frames at about 0, 10, 30, 60 and 120 seconds. Planets held distinct phases and followed the drawn ellipses; labels stayed horizontal and out of the system heading; comets appeared on different curved paths and faded before repeat.
- The stable GitHub Marketplace release is tagged `1.1.0` without a `v` prefix. Live profile and website checks are recorded after the post-release update.

## Existing integration checks

GitHub Pages previously deployed successfully (HTTP 200). The stable tag's Tests workflow passed. The hosted generator Action completed two unchanged runs without making a self-inflating commit.

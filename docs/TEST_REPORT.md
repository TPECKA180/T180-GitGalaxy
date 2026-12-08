# Test report

Local checks on 2026-12-08:

- `python -m pytest -q`: 9 passed.
- `python -m compileall -q src`: passed.
- Parsed generated SVG with Python's XML parser: passed.
- Data provenance: public GitHub REST API snapshot for TPECKA180, 6 selected non-fork repos, 343 unique default-branch commits, 20 releases, 104 release assignments, 239 unreleased commits, 0 ambiguous assignments, 0 unresolved tags.
- Checked generated user SVG source for product/author branding: automated test passed.
- One-million-record synthetic unreleased-commit smoke path: passed; output count matched input count.

Verified live: the SVG loaded visibly in the public GitHub README at 1200×600; the Pages site returned HTTP 200; the GitHub Actions test workflow passed; and two end-to-end generator runs after the self-commit exclusion fix completed with no extra commit on the unchanged second run. Motion over time was not measured. GIF/PNG/MP4 output, the full complex Git-history matrix, and million-node DAG/layout performance are not verified. The project is an early preview and not a 1.0 release.

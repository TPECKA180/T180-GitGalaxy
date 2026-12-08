# Test report

Local checks on 2026-12-08:

- `python -m pytest -q`: 8 passed.
- `python -m compileall -q src`: passed.
- Parsed generated SVG with Python's XML parser: passed.
- Data provenance: public GitHub REST API snapshot for TPECKA180, 5 selected non-fork repos, 341 unique default-branch commits, 20 releases.
- Checked generated user SVG source for product/author branding: automated test passed.
- One-million-record synthetic unreleased-commit smoke path: passed; output count matched input count.

Not checked: browser rendering, live GitHub README animation, GitHub Actions consumer installation, GitHub Pages, GIF/PNG/MP4 output, the full complex Git-history matrix in the master prompt, or million-node DAG/layout performance. A browser file URL was rejected by browser security policy, so no browser claim is made. The project is an early preview and not a 1.0 release.

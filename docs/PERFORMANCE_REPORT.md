# Performance report

## Measured local run

- Account: public `TPECKA180` snapshot, fetched 2026-12-08 11:12 UTC.
- Included repositories: 5 non-fork public repositories (the API listed 14 total, of which 9 were forks excluded by default).
- Unique default-branch commit SHAs: 341.
- Published releases: 20.
- Fetch plus dark SVG generation: about 28 seconds on the local runner (online API collection, tag resolution and render in one run).
- Dark SVG output: 26,182 bytes.
- Static SVG output: 17,886 bytes.
- Automated unit suite: 8 tests, all passing in 0.02 seconds.
- Synthetic one-million-commit smoke path with no releases: 0.586 seconds; all one million were returned in the unreleased set.

The million-commit check exercises deduplication/result handling with an empty release graph; it does not measure a million-node parent DAG. Memory, browser rendering, GIF/MP4 output, full layout scale, and hosted Actions timing have not been measured. These figures are local measurements, not targets or platform guarantees.

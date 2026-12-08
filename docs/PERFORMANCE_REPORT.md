# Performance report

## Measured local run

- Account: public `TPECKA180` snapshot, fetched 2026-12-08 11:42 UTC.
- Included repositories: 6 non-fork public repositories (15 total were listed; 9 forks were excluded by default).
- Unique default-branch commit SHAs after excluding the Action's own refresh commits: 343.
- Published releases: 20.
- Release-assigned commits: 104. Unreleased commits: 239. Ambiguous assignments: 0. Unresolved release tags: 0.
- Fetch plus dark SVG generation: about 30 seconds on the local runner (online API collection, tag resolution and render in one run).
- Dark SVG output: 27,331 bytes.
- Static SVG output: 18,720 bytes.
- Automated unit suite: 9 tests, all passing in 0.05 seconds.
- Synthetic one-million-commit smoke path with no releases: 0.586 seconds; all one million were returned in the unreleased set.

The million-commit check exercises deduplication/result handling with an empty release graph; it does not measure a million-node parent DAG. Memory, browser rendering, GIF/MP4 output, full layout scale, and hosted Actions timing have not been measured. These figures are local measurements, not targets or platform guarantees.

## T180 GitGalaxy 1.1.0 renderer snapshot

- Refreshed account snapshot: 6 public non-fork repositories, 348 unique default-branch commits, 20 releases, 104 release assignments and 244 unreleased commits.
- Animated dark SVG: 46,116 bytes. Static fallback: 21,290 bytes.
- Automated suite: 13 tests passing; all six animated theme examples and the static SVG parse successfully.
- These are sample-artifact measurements, not upper bounds for larger accounts.

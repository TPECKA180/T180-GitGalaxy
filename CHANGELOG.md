# Changelog

## T180 GitGalaxy 1.1.0 — 2026-12-08

### Added

- Deterministic account/repository/release-seeded planetary phases, eccentricity, tilt, and period.
- Ellipse-matched `animateMotion` for release planets and asteroid-belt particles.
- Release labels that follow their planets on a wider callout orbit while staying horizontal.
- Independently seeded curved comet flights with varied direction, timing, tail, brightness, and fade at repeat boundaries.
- Varied star twinkle phases and periods.
- A `speed` setting for the CLI, GitHub Action, and site workflow configurator.
- A reproducible script for refreshing all theme demonstrations from a JSON snapshot.

### Changed

- Scattered repository stars with deterministic maximin spacing; orbit size adapts to account/release density.
- Refreshed all six animated theme examples, the static fallback, and the Pages sample using current public TPECKA180 data.
- Expanded SVG animation tests and documented GitHub README compatibility.

### Scope

- Output is self-contained animated SVG. GIF/PNG/MP4 export is not part of this release.
- Layout is compact rather than a general circle-packing solver; very large accounts and long tags can crowd labels.
- The site configurator creates workflow and README snippets; a full interactive galaxy editor/viewer is not included.
- Source code and documentation are licensed under Apache-2.0. User-generated galaxy assets have no ads, watermarks, generator-author name, or required backlink.

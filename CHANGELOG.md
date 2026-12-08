# Changelog

## 1.1.0-beta.1 — 2026-12-08

### Added

- Deterministic account/repository/release-seeded planetary phases, eccentricity, tilt, and period.
- Ellipse-matched `animateMotion` for release planets and asteroid-belt particles.
- Release labels that follow their planets on a wider callout orbit while staying horizontal.
- Independently seeded curved comet flights with varied direction, timing, tail, brightness, and fade at repeat boundaries.
- Varied star twinkle phases and periods.
- A `speed` setting for the CLI, GitHub Action, and site workflow configurator.
- A reproducible script for refreshing all theme demonstrations from a JSON snapshot.

### Changed

- Reorganized repository systems into a deterministic, adaptive near-square layout with per-cell orbit scaling.
- Refreshed all six animated theme examples, the static fallback, and the Pages sample using current public TPECKA180 data.
- Expanded SVG animation tests and documented GitHub README compatibility.

### Limits

- This is a beta because collision-free large-account label packing, GIF/PNG/MP4 output, and a full interactive viewer remain unfinished.
- No license has been selected or granted; all rights remain reserved.

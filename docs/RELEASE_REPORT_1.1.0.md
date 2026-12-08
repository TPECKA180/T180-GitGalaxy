# Release report: 1.1.0-beta.1

## Included

- Deterministic, independently phased elliptical planet motion that matches its drawn track.
- Release labels move on their own callout orbit at the same phase and period as the planet; counter-rotation keeps text horizontal.
- Asteroid and satellite motion has varied phases/periods. Background stars twinkle with varied periods.
- Account-seeded comets use distinct edge-to-edge curves, speeds, tails, brightness, and delayed fade cycles. They are decorative; they do not represent individual commits.
- Six theme examples, a static fallback, site configurator speed input, and Action/CLI speed support.

## Verification

- Local unit suite: 13 passed.
- `compileall`, site JavaScript syntax check, SVG XML parse, and `git diff --check`: passed.
- Real public account snapshot: 6 non-fork repositories, 348 unique default-branch commits, 20 releases, 104 release-assigned commits, 244 unreleased commits.
- Visual samples inspected around 0, 10, 30, 60, and 120 seconds. Planets moved without visible jumps, release labels remained horizontal and clear of repository headings, and staggered comets faded at repeat boundaries.
- GitHub Actions tests and Pages deployment passed for the published renderer commit. Live profile validation is recorded after README publication.

## Release status and remaining limits

This is a beta, not a stable 1.1.0 release. Large-account collision-free label packing, GIF/PNG/MP4 exports, and a full interactive viewer/configurator remain unfinished. The original `v1.1.0-beta.1` tag predates the author's license selection. Current project sources are licensed under Apache-2.0; generated galaxy assets remain free of advertising, watermarks, generator-author attribution, and required backlinks.

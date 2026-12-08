# User guide

## Themes

Pass one of `deep-space`, `golden-nebula`, `blue-universe`, `violet-cosmos`, `minimal-space`, or `light-cosmos` with `--theme`/the Action input. Use `--static` for a non-animated SVG.

Use `--speed` or the Action `speed` input to set motion speed from 0.2 (slower) to 4 (faster). The default is 1.0.

## Filters

Forks, archived repositories, and prereleases are excluded by default. Enable them with `--include-forks`, `--include-archived`, or `--include-prereleases` in the CLI/Action. Repository include/exclude lists and output formats other than SVG are not implemented yet.

## Refresh

The ready workflow runs daily at 04:17 UTC and can also be started manually. It commits only when the SVG differs. The generated user image carries no product branding.

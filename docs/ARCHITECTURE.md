# Architecture

`gitgalaxy.data.github` fetches public profile, repository, language, commit and release data over REST. `gitgalaxy.analysis.models` provides deterministic size/color functions and a conservative release assignment result. `gitgalaxy.renderers.svg` creates a standalone SVG with orbiting release planets and nested moons. `gitgalaxy.cli` provides online and saved-snapshot rendering. `action.yml` wraps the package for Actions consumers.

API returned fields are preserved in JSON snapshots for auditability. Generated user images contain no generator name, author watermark or return link.

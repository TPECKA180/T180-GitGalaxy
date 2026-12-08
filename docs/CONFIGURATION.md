# Configuration

| Setting | CLI | Action | Default |
|---|---|---|---|
| Account | `--username` | `username` | Required |
| Theme | `--theme` | `theme` | `deep-space` |
| Width/height | `--width`, `--height` | `width`, `height` | 1200 × 600 |
| Animation | default on; `--static` to disable | `static` | Animated |
| Include forks | `--include-forks` | `include-forks` | false |
| Include archived | `--include-archived` | `include-archived` | false |
| Include prereleases | `--include-prereleases` | `include-prereleases` | false |
| Output path | `--output` | `output-path` | `assets/gitgalaxy/galaxy.svg` |
| API token | `GITHUB_TOKEN` env var | `github-token` | GitHub Actions token |

Dimensions are validated (320–4000 wide, 180–2400 high). Output format is SVG only in this preview.

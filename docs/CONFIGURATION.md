# Configuration

| Setting | CLI | Action | Default |
|---|---|---|---|
| Account | `--username` | `username` | Required |
| Theme | `--theme` | `theme` | `deep-space` |
| Width/height | `--width`, `--height` | `width`, `height` | 1200 × 600 |
| Animation | default on; `--static` to disable | `static` | Animated |
| Motion speed | `--speed 0.2` … `--speed 4` | `speed` | 1.0 |
| Include forks | `--include-forks` | `include-forks` | false |
| Include archived | `--include-archived` | `include-archived` | false |
| Include prereleases | `--include-prereleases` | `include-prereleases` | false |
| Output path | `--output` | `output-path` | `assets/gitgalaxy/galaxy.svg` |
| API token | `GITHUB_TOKEN` env var | `github-token` | GitHub Actions token |

Dimensions are validated (320–4000 wide, 180–2400 high). Motion speed accepts 0.2–4. T180 GitGalaxy 1.1.0 generates animated or static SVG output.

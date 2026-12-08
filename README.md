# T180 GitGalaxy

**Your code. Your stars. Your universe.**

Originally created and developed by [TPECKA180 (ТРЕСКА180)](https://github.com/TPECKA180). See [AUTHORS.md](AUTHORS.md) for authorship.

![T180 GitGalaxy logo](./assets/brand/logo-dark-128.png)

Turn public repository history into a quiet, animated star system. Every repository is a star; published releases orbit it as planets. User-generated galaxies remain free of ads, watermarks, the generator author's name, and required backlinks.

> **T180 GitGalaxy 1.1.0:** orbital motion uses deterministic phases and ellipse-matched paths; release labels follow their planets while remaining horizontal; comets use staggered curved flights and fade at loop boundaries. The generator produces self-contained animated SVG galaxies. See [known limitations](docs/KNOWN_LIMITATIONS.md) for current scope.

![Animated TPECKA180 repository galaxy](./assets/gitgalaxy/galaxy.svg)

## Quick Start

Add `.github/workflows/gitgalaxy.yml` to your profile repository:

```yaml
name: Update GitHub Galaxy
on:
  workflow_dispatch:
  schedule:
    - cron: '17 4 * * *'
permissions:
  contents: write
jobs:
  generate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: TPECKA180/T180-GitGalaxy@1.1.0
        with:
          username: ${{ github.repository_owner }}
          speed: '1.0'
      - run: |
          if [[ -n "$(git status --porcelain assets/gitgalaxy/galaxy.svg)" ]]; then
            git config user.name github-actions[bot]
            git config user.email 41898282+github-actions[bot]@users.noreply.github.com
            git add assets/gitgalaxy/galaxy.svg && git commit -m "chore: update GitHub galaxy" && git push
          fi
```

Run the workflow once, then add this to `README.md`:

```markdown
![My GitHub Galaxy](./assets/gitgalaxy/galaxy.svg)
```

For full setup and limitations, see [Installation](docs/INSTALLATION.md) and [Known limitations](docs/KNOWN_LIMITATIONS.md).

## Project links

- [T180 GitGalaxy website](https://tpecka180.github.io/T180-GitGalaxy/)
- [T180 GitGalaxy on GitHub](https://github.com/TPECKA180/T180-GitGalaxy)
- [T180 GitGalaxy on GitHub Marketplace](https://github.com/marketplace/actions/t180-gitgalaxy)

## Generate locally

```sh
python -m pip install .
gitgalaxy --username YOUR_NAME --output assets/gitgalaxy/galaxy.svg --snapshot work/github-data.json
```

Saved snapshots can be rendered offline with `--data snapshot.json`. The API token is optional for public data; set `GITHUB_TOKEN` to raise rate limits.

## Themes

`deep-space`, `golden-nebula`, `blue-universe`, `violet-cosmos`, `minimal-space`, and `light-cosmos`.

## Data notes

Commit counts are unique SHAs from the default branch and can be marked incomplete at API limits. Tags are resolved and commits are assigned to the nearest reachable release descendant in the parent graph. Equal-distance cases are marked ambiguous; side-branch tags remain unresolved. See the [assignment algorithm](docs/COMMIT_ASSIGNMENT_ALGORITHM.md).

## Development

```sh
python -m pytest
```

See [architecture](docs/ARCHITECTURE.md), [competitor research](docs/COMPETITOR_RESEARCH.md), and [API limitations](docs/KNOWN_LIMITATIONS.md).

## License

The T180 GitGalaxy source code and project documentation are licensed under the [Apache License 2.0](LICENSE). See [NOTICE](NOTICE) for project attribution.

Generated galaxy assets contain no advertising, watermarks, generator-author name, or required backlink. This output policy does not add attribution requirements to user-generated galaxy assets.

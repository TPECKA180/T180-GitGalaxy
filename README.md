# T180 GitGalaxy

**Your code. Your stars. Your universe.** · by [TPECKA180](https://github.com/TPECKA180)

![T180 GitGalaxy logo](./assets/brand/logo-dark-128.png)

Turn public repository history into a quiet, animated star system. Every repository is a star; published releases orbit it as planets. Generated user images contain no generator watermark, author credit, ad, or required backlink.

> Early development preview: default-branch release ancestry is implemented; side-branch tags can remain unresolved. Collision-aware large-account layout, GIF/PNG/MP4 export, live GitHub README compatibility, and the complete configurator/viewer remain unfinished or unverified. This is not a 1.0 release.

![Animated TPECKA180 repository galaxy](./assets/gitgalaxy/TPECKA180-galaxy-dark.svg)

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
      - uses: TPECKA180/T180-GitGalaxy@main
        with:
          username: ${{ github.repository_owner }}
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

License selection is pending the author's explicit choice. This preview is not released under a license yet.

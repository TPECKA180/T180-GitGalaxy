# Quick start

Copy this workflow into `.github/workflows/gitgalaxy.yml` in a public profile repository:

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
            git add assets/gitgalaxy/galaxy.svg
            git commit -m "chore: update GitHub galaxy"
            git push
          fi
```

Run the workflow once, then add `![My GitHub Galaxy](./assets/gitgalaxy/galaxy.svg)` to the profile README.

Pin the action to a reviewed version tag for reproducible use after a versioned release exists.

# Installation

1. In your profile repository, create `.github/workflows/gitgalaxy.yml` using the workflow in [QUICK_START.md](QUICK_START.md).
2. Set `username` to your GitHub login. The included example uses the profile repository owner.
3. Run **Actions → Update GitHub Galaxy → Run workflow** once.
4. Add `![My GitHub Galaxy](./assets/gitgalaxy/galaxy.svg)` to your profile `README.md`.
5. The schedule refreshes daily. If there are no visual data changes, no commit is created.

Use the stable action ref `TPECKA180/T180-GitGalaxy@1.1.0` (without a `v` prefix). The workflow needs `contents: write` to commit the generated image. Public profile data can be fetched without a personal access token. Set the optional `github-token` input to `${{ github.token }}` if you need higher API limits. T180 GitGalaxy 1.1.0 outputs self-contained SVG; GIF, PNG and MP4 export are not included.

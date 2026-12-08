# GitHub Actions

`action.yml` is a composite Action. It installs the local Python package into the runner environment, obtains public data, and writes the SVG to the selected workspace path. The calling workflow needs `contents: write` only for the subsequent commit step; the included example commits only when the generated file changes. The optional GitHub token is passed via environment variables rather than interpolated into shell code.

The repository includes a daily schedule and manual dispatch workflow. The `speed` input accepts 0.2–4 and is passed to the CLI. Consumers should pin the stable T180 GitGalaxy tag `@1.1.0` rather than `@main`.

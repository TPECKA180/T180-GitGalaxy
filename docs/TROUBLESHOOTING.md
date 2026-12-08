# Troubleshooting

**API rate limit:** provide the optional `github-token` input. The tool retries briefly on exhausted rate limits and then reports the API error.

**Unknown account / no repositories:** verify the username and whether public repositories are visible. Empty data is not treated as an API failure.

**Image missing in profile README:** confirm the workflow created `assets/gitgalaxy/galaxy.svg`, the Markdown uses a repository-relative path, and the Actions workflow has `contents: write`.

**Animation does not move on GitHub:** use a static SVG until the embedded-SVG behavior is verified for the target README. GitHub README support is not claimed yet.

**A release has no moons:** commits are assigned only when its tag resolves into the default-branch commit graph. Off-branch or missing tags are left unresolved.

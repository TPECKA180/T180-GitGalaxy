# GitHub data model

Each repository record contains its numeric ID, full name/URL, default branch, archived/fork status, Stars (informational only), byte counts by language, deduplicated commit SHAs and parent edges, release metadata/tag target SHA, and truncation flags. The generator's own `github-actions[bot]` commit with the exact message `chore: update GitHub galaxy` is excluded so daily refreshes do not inflate the history they visualize. API data is fetched from the public REST API; no profile-private data is requested.

Commit totals cover the default branch and all API pages until 50,000 commits. Releases are resolved through lightweight or annotated tag refs. Tags not found in the default-branch commit graph are retained as unresolved rather than assigned synthetic counts. The local snapshot includes a fetch timestamp; generated SVG content does not include that timestamp.

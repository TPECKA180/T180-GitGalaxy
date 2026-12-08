# Commit and release assignment

## Data collected

The REST commits endpoint is fully paginated up to the per-repository safety cap (50,000). Each returned commit contributes its SHA and parent SHAs. Release tags are resolved through the Git refs API; annotated tag objects are followed up to eight levels until reaching a commit. Missing, moved, inaccessible, or off-default-branch tag targets are reported as unresolved.

## Deterministic assignment

1. Deduplicate commit SHAs while preserving the API's default-branch history.
2. Resolve each release object to a target commit SHA.
3. Group multiple release tags that point at the same commit into one logical boundary.
4. Run a multi-source breadth-first search from all known release commits toward their parents.
5. Assign each ancestor commit to its nearest reachable release descendant (shortest parent-graph distance).
6. If two distinct release boundaries are equally near, put that SHA in `ambiguous`; never count it twice.
7. Commits reachable from no release boundary remain `unreleased` (the asteroid-belt pool).

This policy uses Git ancestry rather than publication dates. It is exact for the commit graph returned from the default branch. A tag on a side branch is marked unresolved because this version does not fetch arbitrary branch graphs. A truncated API history is also marked incomplete. Per release, at most four moons are drawn in the compact SVG, while the actual assigned count is preserved in the title/data.

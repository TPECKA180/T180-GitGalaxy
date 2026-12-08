# Known limitations

- Commit counts use the paginated default-branch API list, which can be expensive. A safety cap of 50,000 commits per repository reports truncation; inaccessible/private data is not included.
- Release tags are resolved to the default-branch commit graph when possible. Side-branch tags and capped histories remain unresolved/incomplete and are reported in the JSON snapshot.
- Layout is deterministic spiral placement, not collision-aware circle packing. Very large accounts may have overlaps in the compact output.
- Animated SVG uses SMIL. GitHub image proxy and README behavior require live testing before compatibility can be claimed.
- GIF, PNG, MP4, detailed interactive viewer and full configurator are not implemented.
- The action and scheduled update workflow need a live GitHub Actions run in a consumer repository before installation can be called end-to-end verified.

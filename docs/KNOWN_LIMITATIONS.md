# Known limitations

- Commit counts use the paginated default-branch API list, which can be expensive. A safety cap of 50,000 commits per repository reports truncation; inaccessible/private data is not included.
- Release tags are resolved to the default-branch commit graph when possible. Side-branch tags and capped histories remain unresolved/incomplete and are reported in the JSON snapshot.
- Layout is deterministic spiral placement, not collision-aware circle packing. Very large accounts may have overlaps in the compact output.
- The generated SVG was loaded in a live GitHub README at 1200×600. Motion over time has not been measured across frames; SMIL behavior should be treated as unverified. Static SVG is available as fallback.
- GIF, PNG, MP4, detailed interactive viewer and full configurator are not implemented.
- GitHub Actions completed real generation and write runs. The Action excludes its own generated commit to prevent self-inflating history; post-fix idempotence still needs a second unchanged run.
- GitHub Pages deployed successfully and returned HTTP 200.

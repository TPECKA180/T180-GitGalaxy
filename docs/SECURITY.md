# Security and privacy

- Public profile data only; no external server receives account data.
- Tokens are read from environment variables and are never written to snapshots or SVGs.
- No token is required for public data; a token only raises API limits.
- The Action passes user inputs through environment variables to avoid shell-expression injection.
- Generated files are written atomically through a temporary sibling file.
- Public user artwork contains no generator branding or tracking link.
- Do not commit local snapshots containing the full SHA graph unless that is intentional; the example `.gitignore` excludes the TPECKA180 development snapshot.

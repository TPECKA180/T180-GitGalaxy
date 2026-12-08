# Known limitations

- Commit counts cover the paginated default-branch API list, up to 50,000 commits per repository. Private/inaccessible data is not included.
- Side-branch release tags and histories beyond the API cap can remain unresolved or incomplete; see the JSON snapshot.
- Layout is compact rather than a general circle-packing solver. Very long tags and large accounts can still crowd labels.
- Ambient comets are decorative flights seeded by account identity; they do not represent individual commits.
- SVG is the only output format. GIF, PNG and MP4 export are not implemented.
- The site configurator creates workflow and README snippets; a full interactive galaxy editor/viewer is not implemented.
- Static mode is the reliable fallback for hosts that disable SVG animation or for reduced-motion preferences.
- The original `v1.1.0-beta.1` tag predates the license selection. Current project sources are licensed under Apache-2.0; generated galaxy assets remain unbranded and require no backlink.

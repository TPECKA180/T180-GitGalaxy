# Animation engine

The standalone SVG uses SMIL transforms: release planets orbit their repository star, commit satellites orbit their own planet, stars pulse gently, and asteroids orbit outside the release system. Each release has its own period; speed scales all periods. `--static` removes animation elements. Up to four commit satellites are drawn per planet while the real assigned count remains in SVG title text and the JSON snapshot.

`prefers-reduced-motion` is not available to self-contained embedded SVG in every host. Static mode is the reliable reduced-motion option. GitHub image proxy support is not yet verified.

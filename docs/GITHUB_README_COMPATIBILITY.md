# GitHub README compatibility

The self-contained animated SVG uses SVG paths, gradients, text, links, `animateMotion`, and `animateTransform`; it has no scripts, external fonts, or network dependencies. The release artifact is checked in a live GitHub profile README at desktop and mobile widths. Motion is compared over time to verify that planets and comets move through the embedded GitHub image. GitHub's renderer may change independently; retain the generated `--static` SVG as a fallback.

The moving release text is kept horizontal by a counter-rotation relative to the tilted orbit plane. The GitHub image proxy loads the SVG at its natural 1200×600 dimensions and scales it responsively.

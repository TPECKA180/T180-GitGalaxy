# Natural cosmic motion

Each repository and release ID seeds its own deterministic phase, orbit radius, eccentricity, tilt, and period. Planet motion uses a closed SVG ellipse path with `animateMotion`; the drawn ellipse uses the same dimensions and tilt. Release labels are children of their moving planet, with a counter-rotation that keeps text horizontal. First-frame phases are spread across releases instead of starting at one common point.

Commit satellites and unreleased-commit asteroids use separate stable phases and periods. Background stars twinkle with varied phases and periods. Curved comets are seeded per account and flight index; each has a different edge pair, control point, duration, tail length, brightness, and delay. The group rotates to the motion tangent so the tail trails the comet. Opacity fades at loop boundaries to hide the return to its start. These ambient comets are decorative and do not claim to represent particular commits.

The output is deterministic: the same data, dimensions, theme, speed, and options produce the same SVG bytes. `--static` removes motion and leaves a still fallback. The `speed` setting accepts 0.2–4.

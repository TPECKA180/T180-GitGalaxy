"""Deterministic self-contained animated SVG renderer."""
from __future__ import annotations

import hashlib
import html
import math

from gitgalaxy.analysis.models import star_radius, stellar_color

THEMES = {
    "deep-space": ("#050916", "#0b1022", "#e8efff", "#8795b5"),
    "golden-nebula": ("#17101a", "#20121d", "#fff0d4", "#c4a48a"),
    "blue-universe": ("#031426", "#061f35", "#e3f7ff", "#8eb6cb"),
    "violet-cosmos": ("#100b20", "#1c1028", "#f2eaff", "#ae9cca"),
    "minimal-space": ("#07090e", "#10131c", "#f4f6fb", "#a6adbb"),
    "light-cosmos": ("#e7edf7", "#f7f9ff", "#17233b", "#566783"),
}


def _unit(seed: str) -> float:
    """Stable pseudo-random value in [0, 1), independent of Python's hash seed."""
    raw = hashlib.blake2b(seed.encode("utf-8"), digest_size=8).digest()
    return int.from_bytes(raw, "big") / 2**64


def _ellipse_path(rx: float, ry: float, phase: float) -> str:
    """Closed two-arc ellipse beginning at phase; used for the drawn orbit and motion."""
    x, y = rx * math.cos(phase), ry * math.sin(phase)
    return f"M{x:.3f},{y:.3f} A{rx:.3f},{ry:.3f} 0 0 1 {-x:.3f},{-y:.3f} A{rx:.3f},{ry:.3f} 0 0 1 {x:.3f},{y:.3f}"


def _comet_path(seed: str, width: int, height: int) -> tuple[str, float, float]:
    """Create a deterministic, curved edge-to-edge flight and its tangent angle."""
    sides = ("top", "right", "bottom", "left")
    side_a = int(_unit(seed + ":a") * 4)
    side_b = (side_a + 1 + int(_unit(seed + ":b") * 3)) % 4
    u, v = _unit(seed + ":u"), _unit(seed + ":v")
    margin = 32

    def edge(side: str, t: float) -> tuple[float, float]:
        if side == "top": return (margin + t * (width - 2 * margin), -margin)
        if side == "bottom": return (margin + t * (width - 2 * margin), height + margin)
        if side == "left": return (-margin, margin + t * (height - 2 * margin))
        return (width + margin, margin + t * (height - 2 * margin))

    x1, y1 = edge(sides[side_a], u)
    x2, y2 = edge(sides[side_b], v)
    # Alternate inside/outside bends; avoid converging every flight on the center.
    bend = (_unit(seed + ":bend") - .5) * min(width, height) * .75
    dx, dy = x2 - x1, y2 - y1
    length = max(1.0, math.hypot(dx, dy))
    cx = (x1 + x2) / 2 - dy / length * bend
    cy = (y1 + y2) / 2 + dx / length * bend
    angle = math.degrees(math.atan2(cy - y1, cx - x1))
    return f"M{x1:.1f},{y1:.1f} Q{cx:.1f},{cy:.1f} {x2:.1f},{y2:.1f}", angle, length


def _layout_positions(repos: list[dict], width: int, height: int) -> list[tuple[float, float]]:
    """Place systems in a deterministic, irregular star field with maximin spacing."""
    margin_x, margin_y = width * .18, height * .24
    points: list[tuple[float, float]] = []
    for i, repo in enumerate(repos):
        key = str(repo.get("id") or repo.get("full_name") or repo.get("name", i))
        best: tuple[float, float] | None = None
        best_score = -1.0
        for attempt in range(96):
            seed = f"{key}:layout:{attempt}"
            x = margin_x + _unit(seed + ":x") * (width - 2 * margin_x)
            y = margin_y + _unit(seed + ":y") * (height - 2 * margin_y)
            spacing = min(math.hypot(x - px, y - py) for px, py in points) if points else min(width, height)
            score = spacing + _unit(seed + ":tie") * .01
            if score > best_score:
                best, best_score = (x, y), score
        points.append(best or (width / 2, height / 2))
    return points


def render(data: dict, width: int = 1200, height: int = 600, theme: str = "deep-space", animated: bool = True, speed: float = 1.0) -> str:
    bg1, bg2, fg, muted = THEMES.get(theme, THEMES["deep-space"])
    repos = sorted(data.get("repositories", []), key=lambda r: (r.get("id", 0), r.get("name", "")))
    n = max(1, len(repos))
    positions = _layout_positions(repos, width, height)
    items: list[str] = []
    speed = max(.2, float(speed))

    for i, repo in enumerate(repos):
        repo_key = str(repo.get("id") or repo.get("full_name") or repo.get("name", i))
        x, y = positions[i]
        radius = star_radius(repo.get("commits", 0))
        commit_label = f"≥{repo.get('commits', 0):,}" if repo.get("commit_truncated") else f"{repo.get('commits', 0):,}"
        color, _ = stellar_color(repo.get("languages", {}))
        label = html.escape(repo.get("name", "repository"))
        href = html.escape(repo.get("html_url", ""), quote=True)
        releases = repo.get("releases", [])[-8:]
        orbit_base = max(44.0, radius + 28)
        orbit_step = max(18.0, min(24.0, radius * .95))
        max_orbit = orbit_base + max(0, len(releases) - 1) * orbit_step + (10 if repo.get("unreleased_count", 0) else 0)
        orbit_scale = min(1.0, (width * .17) / max_orbit, (height * .17) / max_orbit)
        orbit_scale = max(.42, orbit_scale)
        orbit_base *= orbit_scale
        orbit_step *= orbit_scale
        bodies: list[str] = []

        for j, release in enumerate(releases):
            release_key = str(release.get("id") or release.get("tag") or release.get("name") or j)
            seed = repo_key + ":release:" + release_key
            orbit_rx = orbit_base + j * orbit_step
            eccentricity = .37 + _unit(seed + ":ecc") * .16
            orbit_ry = orbit_rx * eccentricity
            tilt = (_unit(seed + ":tilt") - .5) * 12
            phase = (j * math.tau / max(1, len(releases)) + (_unit(seed + ":phase") - .5) * math.tau / max(1, len(releases)) * .34) % math.tau
            # Small stable perturbations preserve distinct speeds without abrupt changes.
            period = (48 + j * .28 + .8 * _unit(seed + ":speed")) / speed
            path = _ellipse_path(orbit_rx, orbit_ry, phase)
            orbit_anim = (f'<animateMotion path="{path}" dur="{period:.2f}s" begin="0s" repeatCount="indefinite" rotate="0"/>') if animated else ""
            label_rx, label_ry = orbit_rx + 20, orbit_ry + 8
            label_path = _ellipse_path(label_rx, label_ry, phase)
            label_anim = (f'<animateMotion path="{label_path}" dur="{period:.2f}s" begin="0s" repeatCount="indefinite" rotate="0"/>') if animated else ""
            planet_name = html.escape(release.get("name") or release.get("tag") or "release")
            planet_label = html.escape(release.get("tag") or release.get("name") or "release")
            count = max(0, int(release.get("commit_count", 0)))
            qualifier = "at least " if repo.get("commit_truncated") else ""
            shown = min(count, 4)
            moons: list[str] = []
            for moon_index in range(shown):
                moon_radius = 8 + moon_index * 2.4
                moon_seed = seed + f":moon:{moon_index}"
                moon_period = max(5.5, period / (3.3 + moon_index * .55))
                moon_phase = _unit(moon_seed + ":phase") * 360
                moon_anim = f'<animateTransform attributeName="transform" type="rotate" from="{moon_phase:.1f}" to="{moon_phase + 360:.1f}" dur="{moon_period:.2f}s" begin="{_unit(moon_seed + ":delay") * moon_period:.2f}s" repeatCount="indefinite"/>' if animated else ""
                moons.append(f'<g>{moon_anim}<circle cx="{moon_radius:.1f}" cy="0" r="1.35" fill="{muted}"/></g>')
            # The callout belongs to the moving planet. animateMotion never rotates text.
            bodies.append(f'<ellipse cx="0" cy="0" rx="{orbit_rx:.2f}" ry="{orbit_ry:.2f}" transform="rotate({tilt:.2f})" fill="none" stroke="{fg}" stroke-opacity=".14"/><g transform="rotate({tilt:.2f})">{orbit_anim}<circle r="4.4" fill="{color}"/><title>{planet_name}: {qualifier}{count} assigned commits, {shown} satellites shown of {qualifier}{count}</title>{"".join(moons)}</g><g transform="rotate({tilt:.2f})">{label_anim}<g transform="rotate({-tilt:.2f})"><text y="-3" text-anchor="middle" fill="{fg}" font-family="system-ui,Segoe UI,sans-serif" font-size="10">{planet_label}</text></g></g>')

        assignment = repo.get("commit_assignment", {})
        unreleased = max(0, int(repo.get("unreleased_count", len(assignment.get("unreleased", [])))))
        if unreleased:
            belt = orbit_base + len(releases) * orbit_step + 10
            bodies.append(f'<ellipse cx="0" cy="0" rx="{belt:.1f}" ry="{belt*.42:.1f}" fill="none" stroke="{muted}" stroke-opacity=".16" stroke-dasharray="1 4"><title>{unreleased} unreleased commits</title></ellipse>')
            for k in range(min(6, unreleased)):
                seed = repo_key + f":asteroid:{k}"
                period = (61 + k * 11 + _unit(seed + ":period") * 16) / speed
                phase = _unit(seed + ":phase") * math.tau
                asteroid_path = _ellipse_path(belt, belt * .42, phase)
                anim = f'<animateMotion path="{asteroid_path}" dur="{period:.1f}s" begin="0s" repeatCount="indefinite" rotate="0"/>' if animated else ""
                bodies.append(f'<g>{anim}<circle r="{1.1+(k%2)*.5:.1f}" fill="{muted}"/></g>')

        pulse_period = 4.0 + _unit(repo_key + ":pulse") * 4.0
        pulse = f'<animate attributeName="opacity" values=".78;1;.78" dur="{pulse_period:.2f}s" begin="{_unit(repo_key + ":pulse-delay") * pulse_period:.2f}s" repeatCount="indefinite"/>' if animated else ""
        truncated = " (lower bound; API cap reached)" if repo.get("commit_truncated") else ""
        label_clearance = max_orbit * orbit_scale * .5 + 32
        bodies.append(f'<circle r="{radius+7:.1f}" fill="{color}" opacity=".1"/><circle r="{radius:.1f}" fill="{color}">{pulse}</circle><text y="{-label_clearance:.1f}" fill="{muted}" text-anchor="middle" font-family="system-ui,Segoe UI,sans-serif" font-size="10">{commit_label} commits · {len(repo.get("releases", []))} releases</text><text y="{-label_clearance+14:.1f}" fill="{fg}" text-anchor="middle" font-family="system-ui,Segoe UI,sans-serif" font-size="13" font-weight="600">{label}</text>')
        items.append(f'<a href="{href}" target="_blank"><title>{label}: {commit_label} unique commits{truncated}; {unreleased} unreleased commits</title><g transform="translate({x:.1f} {y:.1f})">{"".join(bodies)}</g></a>')

    stars: list[str] = []
    for i in range(90):
        star_seed = f"star:{i}"
        sx = (_unit(star_seed + ":x") * width)
        sy = (_unit(star_seed + ":y") * height)
        opacity = .14 + _unit(star_seed + ":opacity") * .32
        size = .35 + _unit(star_seed + ":size") * .55
        period = 3.2 + _unit(star_seed + ":period") * 10
        phase = _unit(star_seed + ":phase") * period
        twinkle = f'<animate attributeName="opacity" values="{opacity:.2f};{min(.85,opacity+.22):.2f};{opacity:.2f}" dur="{period:.2f}s" begin="{phase:.2f}s" repeatCount="indefinite"/>' if animated else ""
        stars.append(f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="{size:.2f}" fill="{fg}" opacity="{opacity:.2f}">{twinkle}</circle>')

    comets: list[str] = []
    comet_count = min(5, max(2, len(repos))) if repos else 0
    for i in range(comet_count):
        seed = str(data.get("username") or "account") + ":comet:" + str(i)
        path, angle, distance = _comet_path(seed, width, height)
        duration = (5.5 + _unit(seed + ":duration") * 8.5) / speed
        delay = _unit(seed + ":delay") * duration * (i + 1.1)
        tail = 14 + _unit(seed + ":tail") * 34
        radius = .8 + _unit(seed + ":size") * 1.4
        glow = .45 + _unit(seed + ":glow") * .5
        motion = f'<animateMotion path="{path}" dur="{duration:.2f}s" begin="{delay:.2f}s" repeatCount="indefinite" rotate="auto"/>' if animated else ""
        fade = f'<animate attributeName="opacity" values="0;0;{glow:.2f};{glow:.2f};0;0" keyTimes="0;.08;.18;.72;.94;1" dur="{duration:.2f}s" begin="{delay:.2f}s" repeatCount="indefinite"/>' if animated else f'<set attributeName="opacity" to="0"/>'
        comets.append(f'<g>{motion}<g opacity="0">{fade}<path d="M{-tail:.1f},0 Q{-tail*.48:.1f},-1 0,0" fill="none" stroke="{fg}" stroke-width="{max(.6,radius*.7):.2f}" stroke-linecap="round"/><circle r="{radius:.2f}" fill="{fg}"/></g></g>')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="GitHub repository galaxy">
<defs><radialGradient id="space"><stop offset="0" stop-color="{bg2}"/><stop offset="1" stop-color="{bg1}"/></radialGradient></defs>
<rect width="100%" height="100%" rx="18" fill="url(#space)"/>{"".join(stars)}<g>{"".join(items)}</g><g>{"".join(comets)}</g></svg>'''

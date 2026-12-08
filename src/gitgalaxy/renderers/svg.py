"""Self-contained animated SVG renderer with unbranded user artwork."""
from __future__ import annotations
import html, math
from gitgalaxy.analysis.models import star_radius, stellar_color

THEMES = {
    "deep-space": ("#050916", "#0b1022", "#e8efff", "#8795b5"),
    "golden-nebula": ("#17101a", "#20121d", "#fff0d4", "#c4a48a"),
    "blue-universe": ("#031426", "#061f35", "#e3f7ff", "#8eb6cb"),
    "violet-cosmos": ("#100b20", "#1c1028", "#f2eaff", "#ae9cca"),
    "minimal-space": ("#07090e", "#10131c", "#f4f6fb", "#a6adbb"),
    "light-cosmos": ("#e7edf7", "#f7f9ff", "#17233b", "#566783"),
}

def render(data: dict, width: int = 1200, height: int = 600, theme: str = "deep-space", animated: bool = True, speed: float = 1.0) -> str:
    bg1, bg2, fg, muted = THEMES.get(theme, THEMES["deep-space"])
    repos = sorted(data.get("repositories", []), key=lambda r: (r.get("id", 0), r.get("name", "")))
    pad = 70
    # Deterministic spiral, with enough spacing for labels and planetary systems.
    cx, cy = width / 2, height / 2
    golden = math.pi * (3 - math.sqrt(5))
    items = []
    n = max(1, len(repos))
    for i, repo in enumerate(repos):
        r = (0 if n == 1 else math.sqrt((i + .5) / n)) * min(width, height) * .39
        angle = i * golden
        x, y = cx + r * math.cos(angle), cy + r * math.sin(angle)
        sr = star_radius(repo.get("commits", 0))
        commit_label = f"≥{repo.get('commits', 0):,}" if repo.get("commit_truncated") else f"{repo.get('commits', 0):,}"
        color, _ = stellar_color(repo.get("languages", {}))
        label = html.escape(repo.get("name", "repository"))
        href = html.escape(repo.get("html_url", ""), quote=True)
        planets = repo.get("releases", [])[-8:]
        orbit = max(30, sr + 26)
        groups = []
        for j, release in enumerate(planets):
            radius = orbit + j * 12
            period = (24 + j * 13) / max(.2, speed)
            px, py = radius, 0
            planet_name = html.escape(release.get("name") or release.get("tag") or "release")
            planet_label = html.escape((release.get("tag") or release.get("name") or "release")[:18])
            commit_count = max(0, int(release.get("commit_count", 0)))
            count_qualifier = "at least " if repo.get("commit_truncated") else ""
            moon_parts = []
            for moon_index in range(min(commit_count, 4)):
                moon_radius = 7 + moon_index * 2
                moon_period = max(5, period / (3 + moon_index))
                moon_anim = f'<animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="{moon_period:.1f}s" repeatCount="indefinite"/>' if animated else ""
                moon_parts.append(f'<g>{moon_anim}<circle cx="{moon_radius}" cy="0" r="1.25" fill="{muted}"/></g>')
            anim = f'<animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="{period:.1f}s" repeatCount="indefinite"/>' if animated else ""
            groups.append(f'<ellipse cx="0" cy="0" rx="{radius}" ry="{radius*.42:.1f}" fill="none" stroke="{fg}" stroke-opacity=".14"/>')
            groups.append(f'<g>{anim}<g transform="translate({px:.1f} 0)"><circle r="4.2" fill="{color}"/><title>{planet_name}: {count_qualifier}{commit_count} assigned commits, {min(commit_count,4)} satellites shown of {count_qualifier}{commit_count}</title>{"".join(moon_parts)}</g></g><text x="{radius+7:.1f}" y="4" fill="{fg}" font-family="system-ui,Segoe UI,sans-serif" font-size="8">{planet_label}</text>')
        assignment = repo.get("commit_assignment", {})
        asteroid_count = max(0, int(repo.get("unreleased_count", len(assignment.get("unreleased", [])))))
        if asteroid_count:
            belt = orbit + len(planets) * 12 + 13
            groups.append(f'<ellipse cx="0" cy="0" rx="{belt}" ry="{belt*.42:.1f}" fill="none" stroke="{muted}" stroke-opacity=".16" stroke-dasharray="1 4"><title>{count_qualifier}{asteroid_count} unreleased commits</title></ellipse>')
            for asteroid_index in range(min(6, asteroid_count)):
                ax = belt * math.cos(asteroid_index * math.tau / min(6, asteroid_count))
                ay = belt * .42 * math.sin(asteroid_index * math.tau / min(6, asteroid_count))
                asteroid_anim = f'<animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="{(70+asteroid_index*9)/max(.2,speed):.1f}s" repeatCount="indefinite"/>' if animated else ""
                groups.append(f'<g>{asteroid_anim}<circle cx="{belt:.1f}" cy="0" r="{1.1+(asteroid_index%2)*.5:.1f}" fill="{muted}"/></g>')
        # Halo remains conservative for GitHub's image sanitization.
        pulse = f'<animate attributeName="opacity" values=".78;1;.78" dur="5s" repeatCount="indefinite"/>' if animated else ""
        incomplete = " (lower bound; API cap reached)" if repo.get("commit_truncated") else ""
        items.append(f'<a href="{href}" target="_blank"><title>{label}: {commit_label} unique commits{incomplete}; {count_qualifier}{asteroid_count} unreleased commits</title><g transform="translate({x:.1f} {y:.1f})">{"".join(groups)}<circle r="{sr+7:.1f}" fill="{color}" opacity=".1"/><circle r="{sr:.1f}" fill="{color}">{pulse}</circle><text y="{sr+20:.1f}" fill="{fg}" text-anchor="middle" font-family="system-ui,Segoe UI,sans-serif" font-size="13" font-weight="600">{label}</text><text y="{sr+34:.1f}" fill="{muted}" text-anchor="middle" font-family="system-ui,Segoe UI,sans-serif" font-size="10">{commit_label} commits · {len(repo.get("releases", []))} releases</text></g></a>')
    # Starfield is deterministic and contains no generated user/brand labels.
    stars = []
    for i in range(90):
        x = (i * 7919 % 10007) / 10007 * width
        y = (i * 3571 % 9973) / 9973 * height
        opacity = .14 + (i % 7) * .055
        stars.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{.35+(i%3)*.25:.2f}" fill="{fg}" opacity="{opacity:.2f}"/>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="GitHub repository galaxy">
<defs><radialGradient id="space"><stop offset="0" stop-color="{bg2}"/><stop offset="1" stop-color="{bg1}"/></radialGradient></defs>
<rect width="100%" height="100%" rx="18" fill="url(#space)"/>{"".join(stars)}<g>{"".join(items)}</g></svg>'''

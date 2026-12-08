"""Deterministic stellar models and commit/release assignment."""
from __future__ import annotations
import math

LANG_K = {
    "C++": 35000, "C": 9000, "TypeScript": 15000, "Go": 12000, "PowerShell": 11000,
    "Kotlin": 8000, "CSS": 8500, "C#": 7000, "PHP": 6500, "Python": 5778,
    "Shell": 5500, "Java": 4600, "JavaScript": 4200, "HTML": 3800, "Swift": 4800,
    "Ruby": 3000, "Rust": 3200, "": 6500,
}


def star_radius(commits: int, low: float = 7, high: float = 16) -> float:
    """Stable logarithmic size; no cross-repository normalization or popularity input."""
    return round(low + (high - low) * min(1.0, math.log1p(max(0, commits)) / math.log1p(5000)), 2)


def stellar_color(languages: dict[str, int]) -> tuple[str, int]:
    total = sum(max(0, int(v)) for v in languages.values())
    kelvin = round(sum(LANG_K.get(k, 6500) * max(0, int(v)) for k, v in languages.items()) / total) if total else 6500
    # Natural blackbody-inspired warm-to-blue-white palette; no green/purple hues.
    stops = [(2400, "#ff7b32"), (3700, "#ffad55"), (5200, "#ffe1a0"), (6500, "#fff4dc"), (10000, "#dcecff"), (30000, "#8cbcff"), (40000, "#76a8ff")]
    for (ka, ca), (kb, cb) in zip(stops, stops[1:]):
        if kelvin <= kb:
            t = max(0, min(1, (kelvin - ka) / (kb - ka)))
            aa, bb = tuple(bytes.fromhex(ca[1:])[i] for i in range(3)), tuple(bytes.fromhex(cb[1:])[i] for i in range(3))
            return "#" + "".join(f"{round(x+(y-x)*t):02x}" for x, y in zip(aa, bb)), kelvin
    return stops[-1][1], kelvin


def assign_commits_to_releases(commits: list[str], releases: list[dict], parents: dict[str, list[str]] | None = None):
    """Assign each known commit to its nearest descendant release in a supplied DAG.

    Ties are reported as ambiguous. Commits newer than all reachable tags remain unreleased.
    """
    unique = list(dict.fromkeys(commits))
    parents = parents or {}
    aliases_by_sha: dict[str, set[str]] = {}
    unresolved = []
    known_commits = set(unique)
    for release in releases:
        sha = release.get("target_sha")
        if sha and sha in known_commits:
            aliases_by_sha.setdefault(sha, set()).add(release.get("tag") or release.get("name") or "release")
        else:
            unresolved.append(release.get("tag") or release.get("name") or "release")
    by_sha = {sha: [" | ".join(sorted(tags))] for sha, tags in aliases_by_sha.items()}
    # Multi-source BFS through parent edges assigns an ancestor to its nearest reachable tag.
    distances: dict[str, int] = {}
    owners: dict[str, set[str]] = {}
    frontier = [(sha, 0, tuple(sorted(set(tags)))) for sha, tags in sorted(by_sha.items())]
    index = 0
    while index < len(frontier):
        sha, distance, tags = frontier[index]
        index += 1
        previous = distances.get(sha)
        if previous is not None and previous < distance:
            continue
        if previous is None:
            distances[sha], owners[sha] = distance, set(tags)
        elif previous == distance:
            new_tags = set(tags) - owners[sha]
            if not new_tags:
                continue
            owners[sha].update(new_tags)
            tags = tuple(sorted(new_tags))
        else:
            continue
        for parent in sorted(parents.get(sha, [])):
            next_distance = distance + 1
            old = distances.get(parent)
            if old is None or next_distance <= old:
                frontier.append((parent, next_distance, tags))
    groups_by_tag: dict[str, list[str]] = {}
    ambiguous = []
    unreleased = []
    for sha in unique:
        tags = owners.get(sha, set())
        if not tags:
            unreleased.append(sha)
        elif len(tags) > 1:
            ambiguous.append({"sha": sha, "tags": sorted(tags)})
        else:
            groups_by_tag.setdefault(next(iter(tags)), []).append(sha)
    groups = [{"tag": tag, "sha": sha, "commits": groups_by_tag.get(tag, [])} for sha, tags in sorted(by_sha.items()) for tag in tags]
    return {"releases": groups, "unreleased": unreleased, "ambiguous": ambiguous, "unresolved_releases": sorted(unresolved), "method": "nearest reachable release descendant by shortest parent-graph distance"}

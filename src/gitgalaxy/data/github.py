"""Small, dependency-free GitHub REST client for public profile data."""
from __future__ import annotations

import json
import os
import time
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen
from gitgalaxy.analysis.models import assign_commits_to_releases

API = "https://api.github.com"


class GitHubError(RuntimeError):
    pass


def is_generated_galaxy_commit(commit: dict) -> bool:
    """Keep the Action's own refresh commit out of the history it visualizes."""
    author = commit.get("author") or {}
    message = (commit.get("commit") or {}).get("message", "").splitlines()
    return author.get("login") == "github-actions[bot]" and bool(message) and message[0] == "chore: update GitHub galaxy"


def remove_generated_galaxy_commits(commits: list[dict]):
    """Filter generator commits while bridging their graph edges to their parents."""
    generated = {c.get("sha") for c in commits if is_generated_galaxy_commit(c)}
    parents = {c.get("sha"): [p["sha"] for p in c.get("parents", [])] for c in commits}

    def bridge(sha: str):
        stack, seen, result = [sha], set(), set()
        while stack:
            current = stack.pop()
            if current in seen:
                continue
            seen.add(current)
            if current in generated:
                stack.extend(parents.get(current, []))
            else:
                result.add(current)
        return sorted(result)

    clean = [c for c in commits if c.get("sha") not in generated]
    clean_parents = {c["sha"]: sorted({ancestor for parent in parents.get(c["sha"], []) for ancestor in bridge(parent)}) for c in clean}
    return clean, clean_parents, {sha: bridge(sha) for sha in generated}


def get_json(url: str, token: str | None = None):
    headers = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "T180-GitGalaxy"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    for attempt in range(3):
        try:
            with urlopen(Request(url, headers=headers), timeout=30) as response:
                return json.load(response)
        except HTTPError as exc:
            if exc.code == 403 and exc.headers.get("X-RateLimit-Remaining") == "0":
                reset = int(exc.headers.get("X-RateLimit-Reset", "0"))
                delay = max(0, min(reset - int(time.time()), 30))
                if attempt < 2 and delay:
                    time.sleep(delay)
                    continue
            detail = exc.read().decode("utf-8", "replace")[:300]
            raise GitHubError(f"GitHub API returned HTTP {exc.code}: {detail}") from exc
        except (URLError, TimeoutError) as exc:
            if attempt == 2:
                raise GitHubError(f"Could not reach GitHub API: {exc}") from exc
            time.sleep(2**attempt)
    raise GitHubError("GitHub API request failed")


def paged(url: str, token: str | None = None, limit: int = 10000):
    """Follow API pagination; reports truncation instead of pretending it is complete."""
    results = []
    page = 1
    while len(results) < limit:
        separator = "&" if "?" in url else "?"
        batch = get_json(f"{url}{separator}per_page=100&page={page}", token)
        if not isinstance(batch, list) or not batch:
            return results, False
        results.extend(batch[: limit - len(results)])
        if len(batch) < 100:
            return results, False
        page += 1
    return results, True


def resolve_tag(base: str, tag: str, token: str | None):
    """Resolve lightweight and annotated tags to a commit SHA."""
    from urllib.parse import quote
    ref = get_json(base + "/git/ref/tags/" + quote(tag, safe=""), token)
    obj = ref.get("object", {})
    for _ in range(8):
        if obj.get("type") == "commit":
            return obj.get("sha")
        if obj.get("type") != "tag":
            return None
        obj = get_json(base + "/git/tags/" + obj["sha"], token).get("object", {})
    return None


def fetch_account(username: str, token: str | None = None, include_forks: bool = False, include_archived: bool = False, include_prereleases: bool = False):
    username = quote(username.strip(), safe="")
    profile = get_json(f"{API}/users/{username}", token)
    repos, repos_truncated = paged(f"{API}/users/{username}/repos?type=owner&sort=updated", token)
    repos = [r for r in repos if (include_forks or not r.get("fork")) and (include_archived or not r.get("archived"))]
    output = []
    for r in repos:
        owner, name = r["owner"]["login"], r["name"]
        base = f"{API}/repos/{quote(owner, safe='')}/{quote(name, safe='')}"
        languages = get_json(base + "/languages", token)
        commits, commit_truncated = paged(base + "/commits", token, limit=50000)
        commits, commit_parents, generated_bridges = remove_generated_galaxy_commits(commits)
        releases, releases_truncated = paged(base + "/releases", token, limit=10000)
        if not include_prereleases:
            releases = [x for x in releases if not x.get("prerelease", False)]
        releases.sort(key=lambda x: (x.get("published_at") or "", x.get("tag_name") or ""))
        for release in releases:
            try:
                release["target_sha"] = resolve_tag(base, release.get("tag_name", ""), token)
                if release["target_sha"] in generated_bridges:
                    candidates = generated_bridges[release["target_sha"]]
                    release["target_sha"] = candidates[0] if len(candidates) == 1 else None
            except GitHubError:
                release["target_sha"] = None
        release_rows = [{"name": x.get("name") or x.get("tag_name"), "tag": x.get("tag_name"), "published_at": x.get("published_at"), "url": x.get("html_url"), "prerelease": x.get("prerelease", False), "target": x.get("target_commitish"), "target_sha": x.get("target_sha")} for x in releases]
        assignment = assign_commits_to_releases([c["sha"] for c in commits], release_rows, commit_parents)
        counts_by_sha = {g["sha"]: len(g["commits"]) for g in assignment["releases"]}
        seen_sha = set()
        for release in release_rows:
            sha = release.get("target_sha")
            release["commit_count"] = counts_by_sha.get(sha, 0) if sha and sha not in seen_sha else 0
            if sha:
                seen_sha.add(sha)
        for group in assignment["releases"]:
            group["visible_commit_count"] = min(4, len(group["commits"]))
        assignment["unreleased_count"] = len(assignment["unreleased"])
        # A merge may appear in the first-parent branch but only once in this list.
        output.append({
            "id": r["id"], "name": name, "full_name": r["full_name"], "html_url": r["html_url"],
            "description": r.get("description"), "default_branch": r.get("default_branch"),
            "archived": r.get("archived", False), "fork": r.get("fork", False), "stars": r.get("stargazers_count", 0),
            "languages": languages, "commits": len({c["sha"] for c in commits}),
            "commit_shas": [c["sha"] for c in commits], "commit_parents": commit_parents, "commit_truncated": commit_truncated,
            "releases": release_rows, "commit_assignment": assignment, "unreleased_count": len(assignment["unreleased"]),
            "releases_truncated": releases_truncated,
        })
    return {"username": profile["login"], "fetched_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "repositories": output, "repositories_truncated": repos_truncated}

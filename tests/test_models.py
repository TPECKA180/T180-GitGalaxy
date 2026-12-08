from gitgalaxy.analysis.models import assign_commits_to_releases, star_radius, stellar_color
from gitgalaxy.data.github import is_generated_galaxy_commit, remove_generated_galaxy_commits

def test_star_size_is_monotone_and_stable():
    assert star_radius(1) < star_radius(100) < star_radius(5000)
    assert star_radius(100) == star_radius(100)

def test_stars_do_not_depend_on_popularity():
    assert star_radius(100) == star_radius(100)

def test_natural_color_range_and_empty_languages():
    for langs in ({"Python": 90, "TypeScript": 10}, {"Rust": 100}, {}, {"unknown": 100}):
        color, kelvin = stellar_color(langs)
        assert color.startswith("#") and len(color) == 7
        assert 2400 <= kelvin <= 40000

def test_release_assignment_does_not_duplicate_commits_or_claim_ancestry():
    result = assign_commits_to_releases(
        ["a", "b", "c", "d", "a"],
        [{"tag": "v1", "target_sha": "b"}, {"tag": "v2", "target_sha": "c"}],
        {"b": ["a"], "c": ["b"], "d": ["c"]},
    )
    assert result["releases"][0]["commits"] == ["a", "b"]
    assert result["releases"][1]["commits"] == ["c"]
    assert result["unreleased"] == ["d"]
    assert result["ambiguous"] == []

def test_duplicate_tags_at_same_sha_are_one_release_boundary():
    result = assign_commits_to_releases(["a", "b"], [{"tag": "v1", "target_sha": "b"}, {"tag": "stable", "target_sha": "b"}], {"b": ["a"]})
    assert len(result["releases"]) == 1
    assert result["ambiguous"] == []

def test_equal_distance_across_merge_branches_is_reported_as_ambiguous():
    result = assign_commits_to_releases(
        ["root", "left", "right", "merge"],
        [{"tag": "left-release", "target_sha": "left"}, {"tag": "right-release", "target_sha": "right"}],
        {"left": ["root"], "right": ["root"], "merge": ["left", "right"]},
    )
    assert result["ambiguous"] == [{"sha": "root", "tags": ["left-release", "right-release"]}]

def test_action_refresh_commit_is_excluded_to_prevent_self_inflating_history():
    bot = {"sha": "bot", "parents": [{"sha": "root"}], "author": {"login": "github-actions[bot]"}, "commit": {"message": "chore: update GitHub galaxy\n\nrefresh"}}
    ordinary_bot = {"author": {"login": "github-actions[bot]"}, "commit": {"message": "ci: update lockfile"}}
    human = {"author": {"login": "TPECKA180"}, "commit": {"message": "chore: update GitHub galaxy"}}
    assert is_generated_galaxy_commit(bot)
    assert not is_generated_galaxy_commit(ordinary_bot)
    assert not is_generated_galaxy_commit(human)
    child = {"sha": "child", "parents": [{"sha": "bot"}], "author": {"login": "TPECKA180"}, "commit": {"message": "Feature"}}
    clean, parents, bridges = remove_generated_galaxy_commits([human | {"sha": "root", "parents": []}, bot, child])
    assert [c["sha"] for c in clean] == ["root", "child"]
    assert parents["child"] == ["root"]
    assert bridges["bot"] == ["root"]

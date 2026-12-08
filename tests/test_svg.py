import xml.etree.ElementTree as ET
import pytest
from gitgalaxy.renderers.svg import render
from gitgalaxy.cli import main

def test_svg_is_well_formed_animated_and_unbranded():
    data = {"repositories": [{"name": "A < B", "html_url": "https://github.com/x/a", "commits": 12, "languages": {"Python": 10}, "releases": [{"name": "v1", "tag": "v1"}]}]}
    svg = render(data)
    root = ET.fromstring(svg)
    assert root.attrib["width"] == "1200"
    assert "animateMotion" in svg and "v1: 0 assigned commits" in svg
    assert "T180 GitGalaxy" not in svg and "TPECKA180" not in svg

def test_static_has_no_animation():
    assert "animate" not in render({"repositories": []}, animated=False)


def test_motion_is_deterministic_and_release_labels_follow_planets():
    data = {"username": "sample", "repositories": [{
        "id": 17, "name": "sample", "html_url": "https://github.com/x/sample", "commits": 30,
        "languages": {"Python": 50}, "unreleased_count": 4,
        "releases": [{"tag": "v1.0", "commit_count": 3}, {"tag": "v1.1", "commit_count": 2}],
    }]}
    svg = render(data)
    assert svg == render(data)
    root = ET.fromstring(svg)
    ns = {"s": "http://www.w3.org/2000/svg"}
    animated_groups = [g for g in root.findall(".//s:g", ns) if g.find("s:animateMotion", ns) is not None]
    release_groups = [g for g in animated_groups if g.find(".//s:text", ns) is not None]
    assert {g.find(".//s:text", ns).text for g in release_groups} == {"v1.0", "v1.1"}
    assert len({g.find("s:animateMotion", ns).attrib["path"] for g in release_groups}) == 2
    assert all(g.find("s:animateMotion", ns).attrib["rotate"] == "0" for g in release_groups)


def test_comets_have_distinct_curved_flights_and_fade_cycles():
    data = {"username": "sample", "repositories": [{"id": 3, "name": "x", "commits": 1}]}
    root = ET.fromstring(render(data))
    ns = {"s": "http://www.w3.org/2000/svg"}
    comet_groups = [g for g in root.findall(".//s:g", ns) if (g.find("s:animateMotion", ns) is not None and " Q" in g.find("s:animateMotion", ns).attrib.get("path", ""))]
    comet_motions = [g.find("s:animateMotion", ns) for g in comet_groups]
    assert len(comet_motions) >= 2
    assert len({m.attrib["path"] for m in comet_motions}) == len(comet_motions)
    assert all(m.attrib["rotate"] == "auto" for m in comet_motions)
    assert all(any(a.attrib.get("attributeName") == "opacity" for a in g.findall(".//s:animate", ns)) for g in comet_groups)


def test_all_themes_are_well_formed_and_static_fallback_is_deterministic():
    from gitgalaxy.renderers.svg import THEMES
    data = {"username": "theme-check", "repositories": [{"id": 1, "name": "x", "commits": 2}]}
    for theme in THEMES:
        svg = render(data, theme=theme)
        ET.fromstring(svg)
        assert svg == render(data, theme=theme)
    static = render(data, animated=False)
    ET.fromstring(static)
    assert "animate" not in static


def test_cli_rejects_out_of_range_speed():
    with pytest.raises(SystemExit):
        main(["--username", "test-user", "--speed", "0.1"])

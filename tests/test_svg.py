import xml.etree.ElementTree as ET
from gitgalaxy.renderers.svg import render

def test_svg_is_well_formed_animated_and_unbranded():
    data = {"repositories": [{"name": "A < B", "html_url": "https://github.com/x/a", "commits": 12, "languages": {"Python": 10}, "releases": [{"name": "v1", "tag": "v1"}]}]}
    svg = render(data)
    root = ET.fromstring(svg)
    assert root.attrib["width"] == "1200"
    assert "animateTransform" in svg and "v1: 0 assigned commits" in svg
    assert "T180 GitGalaxy" not in svg and "TPECKA180" not in svg

def test_static_has_no_animation():
    assert "animate" not in render({"repositories": []}, animated=False)

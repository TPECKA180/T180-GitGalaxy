"""Regenerate published theme examples from a saved public GitHub snapshot."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from gitgalaxy.renderers.svg import THEMES, render


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("snapshot", type=Path, help="JSON created by gitgalaxy --snapshot")
    args = parser.parse_args()
    data = json.loads(args.snapshot.read_text(encoding="utf-8"))
    root = Path(__file__).resolve().parents[1]
    names = {
        "deep-space": "TPECKA180-galaxy-dark.svg",
        "golden-nebula": "TPECKA180-galaxy-golden-nebula.svg",
        "blue-universe": "TPECKA180-galaxy-blue-universe.svg",
        "violet-cosmos": "TPECKA180-galaxy-violet-cosmos.svg",
        "minimal-space": "TPECKA180-galaxy-minimal-space.svg",
        "light-cosmos": "TPECKA180-galaxy-light.svg",
    }
    for theme in THEMES:
        svg = render(data, theme=theme)
        (root / "assets" / "gitgalaxy" / names[theme]).write_text(svg, encoding="utf-8")
    dark = render(data)
    (root / "assets" / "gitgalaxy" / "galaxy.svg").write_text(dark, encoding="utf-8")
    (root / "site" / "example.svg").write_text(dark, encoding="utf-8")
    static = render(data, animated=False)
    (root / "assets" / "gitgalaxy" / "TPECKA180-galaxy-static.svg").write_text(static, encoding="utf-8")


if __name__ == "__main__":
    main()

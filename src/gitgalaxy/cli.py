from __future__ import annotations
import argparse, json, os, sys
from pathlib import Path
from gitgalaxy.data.github import fetch_account, GitHubError
from gitgalaxy.renderers.svg import render, THEMES

def main(argv=None):
    p = argparse.ArgumentParser(prog="gitgalaxy", description="Render a public GitHub account as an animated galaxy.")
    p.add_argument("--username", required=True)
    p.add_argument("--output", default="assets/gitgalaxy/galaxy.svg")
    p.add_argument("--data", help="Render a previously fetched JSON snapshot (offline).")
    p.add_argument("--snapshot", help="Save fetched data to this JSON file.")
    p.add_argument("--theme", choices=sorted(THEMES), default="deep-space")
    p.add_argument("--width", type=int, default=1200)
    p.add_argument("--height", type=int, default=600)
    p.add_argument("--speed", type=float, default=1.0)
    p.add_argument("--static", action="store_true")
    p.add_argument("--include-forks", action="store_true")
    p.add_argument("--include-archived", action="store_true")
    p.add_argument("--include-prereleases", action="store_true")
    args = p.parse_args(argv)
    if not (320 <= args.width <= 4000 and 180 <= args.height <= 2400):
        p.error("width must be 320..4000 and height 180..2400")
    if not (.2 <= args.speed <= 4):
        p.error("speed must be 0.2..4")
    token = os.environ.get("GITHUB_TOKEN")
    try:
        if args.data:
            data = json.loads(Path(args.data).read_text(encoding="utf-8"))
        else:
            data = fetch_account(args.username, token, args.include_forks, args.include_archived, args.include_prereleases)
        if args.snapshot:
            Path(args.snapshot).parent.mkdir(parents=True, exist_ok=True)
            Path(args.snapshot).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        svg = render(data, args.width, args.height, args.theme, not args.static, args.speed)
        target = Path(args.output)
        target.parent.mkdir(parents=True, exist_ok=True)
        temp = target.with_suffix(target.suffix + ".tmp")
        temp.write_text(svg, encoding="utf-8")
        temp.replace(target)
        print(f"Wrote {target} ({len(data.get('repositories', []))} repositories)")
    except (GitHubError, OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"gitgalaxy: {exc}", file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

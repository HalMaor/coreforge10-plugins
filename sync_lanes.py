#!/usr/bin/env python3
"""Sync all 7 git submodules (tracking live `main`) and optional local sovereign lane clones."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parent
CATALOG = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Update git submodules to latest remote `main` across all 7 sovereign plugin repos.")
    parser.add_argument("--lanes-dir", type=Path, default=None, help="Optional directory of standalone sovereign clones to fast-forward")
    args = parser.parse_args(argv)

    if (ROOT / ".gitmodules").is_file():
        subprocess.check_call(["git", "-C", str(ROOT), "submodule", "update", "--init", "--remote"])

    for entry in CATALOG["plugins"]:
        sub = ROOT / entry["submodule_path"]
        sha = "-"
        if (sub / ".git").exists():
            sha = subprocess.check_output(["git", "-C", str(sub), "rev-parse", "--short", "HEAD"]).decode().strip()
        print(f"  submodule {entry['id']:12s} ({entry['repo']:28s}) @ {sha}")

    if args.lanes_dir and args.lanes_dir.is_dir():
        print("-" * 68)
        for entry in CATALOG["plugins"]:
            repo_name = entry["repo"].split("/", 1)[1]
            lane = args.lanes_dir / repo_name
            if (lane / ".git").exists():
                dirty = subprocess.check_output(["git", "-C", str(lane), "status", "--porcelain"]).decode().strip()
                subprocess.check_call(["git", "-C", str(lane), "fetch", "origin"])
                if not dirty:
                    subprocess.call(["git", "-C", str(lane), "merge", "--ff-only", f"origin/{entry['branch']}"])
                sha = subprocess.check_output(["git", "-C", str(lane), "rev-parse", "--short", "HEAD"]).decode().strip()
                state = "clean" if not dirty else "DIRTY (skipped ff-merge)"
                print(f"  lane      {repo_name:28s} @ {sha} ({state})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Live-tracking catalog & clean per-platform fetcher for CoreForge 10 sovereign plugin repos.

Zero static-submodule lag: queries and fetches the LIVE `main` branch (or latest release tag)
directly from each sovereign HalMaor/coreforge10-* repository, even when this umbrella repo was
cloned without `--recurse-submodules` or before a submodule pointer bump.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import tempfile
import urllib.error
import urllib.request

ROOT = Path(__file__).resolve().parent
CATALOG_PATH = ROOT / "catalog.json"
UA = "CoreForge10-PluginCatalog/1.0 (+https://coreforge10.com/plugins/)"


def load_catalog() -> dict:
    return json.loads(CATALOG_PATH.read_text(encoding="utf-8"))


def github_json(url: str, timeout: float = 10.0) -> dict | list | None:
    headers = {"User-Agent": UA, "Accept": "application/vnd.github+json"}
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except (urllib.error.URLError, TimeoutError, ValueError):
        return None


def detect_installed_hosts(catalog: dict, home: Path) -> list[dict]:
    found = []
    for entry in catalog["plugins"]:
        hits = []
        for rel in entry.get("detect_paths", []):
            candidate = Path(rel.replace("~", str(home)))
            if candidate.exists():
                hits.append(str(candidate))
        if hits:
            found.append({**entry, "detected_at": hits})
    return found


def live_repo_state(entry: dict) -> dict:
    repo = entry["repo"]
    branch = entry.get("branch", "main")
    commit_data = github_json(f"https://api.github.com/repos/{repo}/commits/{branch}")
    rel_data = github_json(f"https://api.github.com/repos/{repo}/releases/latest")
    sub_dir = ROOT / entry["submodule_path"]
    local_sha = None
    if (sub_dir / ".git").exists():
        try:
            local_sha = subprocess.check_output(
                ["git", "-C", str(sub_dir), "rev-parse", "HEAD"],
                stderr=subprocess.DEVNULL,
            ).decode().strip()
        except subprocess.SubprocessError:
            local_sha = None
    return {
        "id": entry["id"],
        "repo": repo,
        "live_branch": branch,
        "live_head_sha": (commit_data or {}).get("sha") if isinstance(commit_data, dict) else None,
        "latest_release_tag": (rel_data or {}).get("tag_name") if isinstance(rel_data, dict) else None,
        "submodule_sha": local_sha,
        "agent_client_id": entry["agent_client_id"],
        "native_install_hint": entry["native_install_hint"],
    }


def fetch_live_plugin(entry: dict, dest_root: Path, ref: str = "") -> Path:
    """Fetch the live sovereign repository directly from GitHub (git clone --depth 1 or tarball fallback)."""
    target_ref = ref or entry.get("branch", "main")
    dest = dest_root / f"coreforge10-{entry['id']}" if entry["id"] != "db-stream" else dest_root / "coreforge10-db"
    if dest.exists():
        if (dest / ".git").exists():
            subprocess.check_call(["git", "-C", str(dest), "fetch", "--depth", "1", "origin", target_ref])
            subprocess.check_call(["git", "-C", str(dest), "checkout", "-q", "FETCH_HEAD"])
            return dest
        shutil.rmtree(dest)

    dest.parent.mkdir(parents=True, exist_ok=True)
    if shutil.which("git"):
        subprocess.check_call(
            ["git", "clone", "--depth", "1", "--branch", target_ref, entry["git_url"], str(dest)]
        )
        return dest

    tar_url = f"https://codeload.github.com/{entry['repo']}/tar.gz/{target_ref}"
    req = urllib.request.Request(tar_url, headers={"User-Agent": UA})
    with tempfile.TemporaryDirectory() as tmpdir:
        archive = Path(tmpdir) / "repo.tar.gz"
        with urllib.request.urlopen(req, timeout=20.0) as resp:
            archive.write_bytes(resp.read())
        with tarfile.open(archive, "r:gz") as tf:
            tf.extractall(tmpdir, filter="data")
        extracted = [p for p in Path(tmpdir).iterdir() if p.is_dir()]
        if not extracted:
            raise RuntimeError(f"Empty archive from {tar_url}")
        shutil.move(str(extracted[0]), str(dest))
    return dest


def main(argv: list[str] | None = None) -> int:
    catalog = load_catalog()
    by_id = {p["id"]: p for p in catalog["plugins"]}

    parser = argparse.ArgumentParser(
        description="CoreForge 10 Umbrella Plugin Router — fetches live latest plugins from sovereign per-agent repos."
    )
    parser.add_argument("--status", action="store_true", help="Query live GitHub HEAD & latest release for all 7 sovereign plugin repos")
    parser.add_argument("--detect", action="store_true", help="Detect AI coding assistants installed on this computer and show isolated install commands")
    parser.add_argument("--fetch", metavar="CLIENT_ID", choices=sorted(["all", *by_id.keys()]), help="Fetch live latest sovereign repo(s) straight from GitHub")
    parser.add_argument("--dest", type=Path, default=ROOT / "fetched", help="Destination directory for --fetch (default: ./fetched)")
    parser.add_argument("--ref", default="", help="Optional git tag or branch override for --fetch (defaults to live main)")
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON output")
    args = parser.parse_args(argv)

    home = Path.home()

    if args.fetch:
        targets = list(by_id.values()) if args.fetch == "all" else [by_id[args.fetch]]
        fetched = []
        for entry in targets:
            path = fetch_live_plugin(entry, args.dest.expanduser().resolve(), ref=args.ref)
            fetched.append({"id": entry["id"], "repo": entry["repo"], "path": str(path), "install": entry["native_install_hint"]})
        if args.json:
            print(json.dumps({"ok": True, "fetched": fetched}, indent=2))
        else:
            for item in fetched:
                print(f"[OK] {item['id']:12s} -> {item['path']}")
                print(f"     Install into private host dir: {item['install']}")
        return 0

    if args.detect:
        detected = detect_installed_hosts(catalog, home)
        if args.json:
            print(json.dumps({"ok": True, "home": str(home), "detected": detected}, indent=2))
        else:
            print(f"Detected {len(detected)} AI platform environment(s) on {home}:")
            for item in detected:
                print(f"  * {item['id']:12s} ({item['repo']})")
                print(f"    Detected at : {', '.join(item['detected_at'])}")
                print(f"    Clean setup : {item['native_install_hint']}")
        return 0

    # Default or --status: live status across all 7 sovereign repositories
    states = [live_repo_state(entry) for entry in catalog["plugins"]]
    if args.json:
        print(json.dumps({"ok": True, "umbrella": catalog["umbrella_repo"], "plugins": states}, indent=2))
    else:
        print("CoreForge 10 — Live Sovereign Plugin Repository Matrix")
        print("=" * 78)
        for st in states:
            live_short = (st["live_head_sha"] or "offline")[:10]
            tag = st["latest_release_tag"] or "-"
            print(f"  {st['id']:12s} | https://github.com/{st['repo']:28s} | release: {tag:8s} | live main: {live_short}")
            print(f"               | {st['native_install_hint']}")
        print("=" * 78)
        print("Tip: Run `python3 doctor.py` to check multi-agent isolation & local CF-10 engine status.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

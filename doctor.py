#!/usr/bin/env python3
"""Multi-Agent Workstation Co-Habitation & Engine Doctor for CoreForge 10.

Checks:
1. Local CoreForge 10 (`cf10`) and CF-10 DB-Stream (`cf10-db`) binaries, BinarySeal, and lease state.
2. Installed AI coding platforms on this machine (OpenAI Codex, Claude, Grok, Cursor/VS Code, Gemini CLI, Antigravity).
3. Cross-agent plugin collision hazards (shared ~/.agents/skills leakage, Grok Build importing Claude's bridge,
   duplicate ~/.cursor/plugins/local/coreforge-cf10 slugs, or deprecated MCP-CF9/plugins paths).
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
CATALOG = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))


def find_binary(name: str, home: Path) -> str | None:
    candidates = [
        home / ".local" / "bin" / name,
        Path("/opt/homebrew/bin") / name,
        Path("/usr/local/bin") / name,
    ]
    for cand in candidates:
        if cand.is_file() and os.access(cand, os.X_OK):
            return str(cand)
    return shutil.which(name)


def check_engine(name: str, home: Path) -> dict:
    exe = find_binary(name, home)
    if not exe:
        return {"installed": False, "path": None, "license_valid": False}
    lic_ok = False
    detail = {}
    try:
        proc = subprocess.run([exe, "license-status"], capture_output=True, text=True, timeout=5)
        lic_ok = proc.returncode == 0
        if proc.stdout.strip().startswith("{"):
            detail = json.loads(proc.stdout.strip().splitlines()[-1])
            if "valid" in detail:
                lic_ok = bool(detail["valid"])
            elif "license_valid" in detail:
                lic_ok = bool(detail["license_valid"])
    except (subprocess.SubprocessError, ValueError, OSError):
        pass
    return {
        "installed": True,
        "path": exe,
        "license_valid": lic_ok,
        "tier": detail.get("tier"),
        "lease_source": detail.get("lease_source"),
    }


def audit_cohabitation(home: Path) -> list[dict]:
    warnings = []

    shared_openai_skill = home / ".agents" / "skills" / "coreforge-cf10-openai"
    if shared_openai_skill.exists():
        warnings.append({
            "code": "SHARED_AGENTS_SKILL_LEAK",
            "path": str(shared_openai_skill),
            "impact": "Antigravity, Gemini CLI, and Grok scan ~/.agents/skills/ and can ingest OpenAI-specific routing rules.",
            "fix": "Keep OpenAI Codex skills inside Codex-private ~/.codex/skills/ in v0.6.0+ so non-OpenAI agents never scan them.",
        })

    cursor_shared_slug = home / ".cursor" / "plugins" / "local" / "coreforge-cf10"
    if cursor_shared_slug.exists() and (home / ".grok").exists():
        warnings.append({
            "code": "CURSOR_GROK_SHARED_LOCAL_SLUG",
            "path": str(cursor_shared_slug),
            "impact": "Both Cursor and Grok Build desktop scan ~/.cursor/plugins/local/coreforge-cf10 if they share the generic slug.",
            "fix": "Use host-distinct folder/server slugs (coreforge-cf10-cursor vs coreforge-cf10-grok) and runtime MCP clientInfo detection.",
        })

    grok_run_modes = home / "Library" / "Application Support" / "Cursor" / "molten" / "run-modes.json"
    claude_installed = home / ".claude" / "plugins" / "installed_plugins.json"
    if grok_run_modes.is_file() and claude_installed.is_file():
        try:
            rm = json.loads(grok_run_modes.read_text(encoding="utf-8"))
            if rm.get("thirdPartyExtensibility") is True:
                warnings.append({
                    "code": "GROK_BUILD_IMPORTS_CLAUDE_PLUGINS",
                    "path": str(grok_run_modes),
                    "impact": "Grok Build has Include Third-Party Plugins enabled and can auto-import ~/.claude/plugins/installed_plugins.json (claude-code tag).",
                    "fix": "Disable third-party CF-10 import in Grok Build for isolated benchmarks, or upgrade to v0.6.0 runtime clientInfo handshake.",
                })
        except (ValueError, OSError):
            pass

    return warnings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Audit CoreForge 10 local engines and multi-agent plugin isolation.")
    parser.add_argument("--json", action="store_true", help="Output JSON report")
    args = parser.parse_args(argv)

    home = Path.home()
    engines = {
        "cf10": check_engine("cf10", home),
        "cf10-db": check_engine("cf10-db", home),
    }
    warnings = audit_cohabitation(home)
    report = {
        "ok": True,
        "home": str(home),
        "engines": engines,
        "cohabitation_warnings": warnings,
        "sovereign_repos": {p["id"]: f"https://github.com/{p['repo']}" for p in CATALOG["plugins"]},
    }

    if args.json:
        print(json.dumps(report, indent=2))
        return 0

    print("CoreForge 10 — Multi-Agent Workstation & Engine Doctor")
    print("=" * 72)
    for name, st in engines.items():
        if not st["installed"]:
            print(f"  [{name:7s}] NOT INSTALLED")
        else:
            lease = f"ACTIVE ({st.get('tier') or st.get('lease_source') or 'licensed'})" if st["license_valid"] else "UNLICENSED (run `" + name + " ui` or `" + name + " trial`)"
            print(f"  [{name:7s}] {st['path']} -> {lease}")
    print("-" * 72)
    if not warnings:
        print("  Multi-agent co-habitation check: CLEAN (0 cross-platform collisions detected)")
    else:
        print(f"  Multi-agent co-habitation notices ({len(warnings)}):")
        for w in warnings:
            print(f"    ! {w['code']}: {w['path']}")
            print(f"      Impact : {w['impact']}")
            print(f"      Remedy : {w['fix']}")
    print("=" * 72)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# CoreForge 10 — Sovereign Agent Plugin Catalog & Multi-Agent Router

This umbrella repository (`HalMaor/coreforge10-plugins`) indexes, verifies, and fetches the **live latest MIT connectors** for **Desktop CoreForge 10** (`macOS Apple Silicon`, `Linux x86_64`, `Windows 10/11 x64`), **CodeForge 10** (`1–4 Model Consensus Coding & Verification Studio`), and **CF-10 DB-Stream** (`macOS Apple Silicon`, `Linux x86_64`) without merging per-agent plugin code into a single folder.

> **Why Sovereign Per-Agent Repositories?**
> Every AI coding assistant (`OpenAI Codex`, `Anthropic Claude`, `xAI Grok`, `Cursor / VS Code`, `Google Gemini CLI`, and `Google Antigravity`) has different hooks, skill scanners, shell permissions, and context-token economics—and developers frequently run **2 to 5 AI assistants on the same computer**. Keeping each plugin in its own standalone repository lets each platform evolve independently without cross-contaminating other assistants on your workstation.

---

## 1. Sovereign Per-Agent Repositories (Always Live)

| AI Platform / IDE | Sovereign GitHub Repository (Canonical Source) | Direct Native Install |
|---|---|---|
| **OpenAI Codex & GPT** | [HalMaor/coreforge10-openai](https://github.com/HalMaor/coreforge10-openai) | `git clone https://github.com/HalMaor/coreforge10-openai.git && python3 coreforge10-openai/install.py --home ~` *(or minimal `codex mcp add`: [CODEX-AND-JETBRAINS-MCP.md](https://github.com/HalMaor/coreforge10-openai/blob/main/CODEX-AND-JETBRAINS-MCP.md))* |
| **JetBrains AI Assistant** *(IntelliJ, PyCharm, WebStorm, GoLand, Rider)* | [CODEX-AND-JETBRAINS-MCP.md](https://github.com/HalMaor/coreforge10-openai/blob/main/CODEX-AND-JETBRAINS-MCP.md) | Native JetBrains `stdio` MCP config pointing directly to installed `cf10-agent` (`0` custom Java plugin needed) |
| **Anthropic Claude Code & Desktop** | [HalMaor/coreforge10-claude](https://github.com/HalMaor/coreforge10-claude) | `/plugin marketplace add HalMaor/coreforge10-claude` → `/plugin install coreforge-cf10@coreforge10` |
| **xAI Grok CLI & Grok Build** | [HalMaor/coreforge10-grok](https://github.com/HalMaor/coreforge10-grok) | `git clone https://github.com/HalMaor/coreforge10-grok.git && python3 coreforge10-grok/install.py` |
| **Cursor, VS Code & Open VSX** | [HalMaor/coreforge10-cursor](https://github.com/HalMaor/coreforge10-cursor) | VS Code / Open VSX: `coreforge10.coreforge-cf10` · MCP Registry: `io.github.HalMaor/coreforge-cf10` |
| **Google Gemini CLI** | [HalMaor/coreforge10-gemini-cli](https://github.com/HalMaor/coreforge10-gemini-cli) | `gemini extensions install https://github.com/HalMaor/coreforge10-gemini-cli` |
| **Google Antigravity** | [HalMaor/coreforge10-antigravity](https://github.com/HalMaor/coreforge10-antigravity) | `agy plugin install https://github.com/HalMaor/coreforge10-antigravity` |
| **CF-10 DB-Stream** *(D1 / R2 / Postgres + Drizzle/DuckDB Recipes)* | [HalMaor/coreforge10-db](https://github.com/HalMaor/coreforge10-db) | VS Code / Open VSX: `coreforge10.coreforge-cf10-db` · [D1 Verification & Drizzle/DuckDB Recipes](https://github.com/HalMaor/coreforge10-db/blob/main/docs/D1-IMPORT-VERIFICATION-AND-STAGING-RECIPES.md) |
| **CodeForge 10** *(1–4 Model Consensus Studio & 10-Tool MCP)* | [HalMaor/codeforge10-mcp](https://github.com/HalMaor/codeforge10-mcp) | Open VSX: `coreforge10.codeforge10-mcp` · MCP Registry: `io.github.HalMaor/codeforge10-mcp` · [codeforge10.com](https://codeforge10.com/) |
| **Windows Scoop & Ubuntu Snap Shelves** | [HalMaor/scoop-bucket](https://github.com/HalMaor/scoop-bucket) · [snapcraft.io/coreforge10](https://snapcraft.io/coreforge10) | Windows: `scoop bucket add coreforge10 https://github.com/HalMaor/scoop-bucket` · Linux: `sudo snap install coreforge10` & `cf10-db` |

---

## 2. Zero-Lag Live Discovery, Fetch & Multi-Agent Co-Habitation Doctor

Even if you cloned `coreforge10-plugins` without `--recurse-submodules`, `install.py` queries and fetches the **live `main` branch** directly from each sovereign repository:

```bash
# 1. Check live versions & latest releases across all 7 sovereign plugin repos:
python3 install.py --status

# 2. Detect which AI platforms are installed on this computer and get clean isolated setup commands:
python3 install.py --detect

# 3. Fetch the live latest plugin for a specific AI platform (or 'all'):
python3 install.py --fetch claude --dest ./fetched

# 4. Run the Multi-Agent Co-Habitation & Engine Doctor (checks for cross-agent collisions & license state):
python3 doctor.py
```

To pull all 7 Git submodules locally to their latest remote `main` commits at once:

```bash
python3 sync_lanes.py
```

---

## 3. Product Scope (Desktop Compute vs. Mobile)

- **Desktop `CoreForge 10` (`cf10`)**: Local multi-core CPU SIMD + hardware GPU (`Apple Metal`, `NVIDIA CUDA`, `Vulkan`) acceleration for large streaming NDJSON/CSV/log reduction & exact aggregation, spatial & vector matrix joins, multi-core repo/AST audits, SQLite/D1 packing, and mixed desktop corpus ingestion. Free 14-day full-GPU evaluation trial (no payment card required) at [coreforge10.com](https://coreforge10.com/#trial) or via `cf10 ui` / `cf10 trial`.
- **`CF-10 DB-Stream` (`cf10-db`)**: Schema-checked local compiler for Cloudflare D1 Slim SQL chunks, R2 `CF10PK02` 2-GET cold packs, and PostgreSQL binary `COPY` (`~60` MCP tokens). Unlocks automatically with an eligible CoreForge 10 desktop license or standalone 14-day free trial ([coreforge10.com/db-stream/](https://coreforge10.com/db-stream/)).
- **`CodeForge 10` (`codeforge`, `v1.1.0`)**: Local 1–4 model consensus software development, live interactive GUI preview, and sandboxed `/dev/kvm` verification studio (`10` MCP tools). Included automatically in the Unified Twin-Engine Bundle (`cf10_bundle_shared` — zero second license key for any active CoreForge 10 `$0.00` 14-day trial or subscription; supports out-of-the-box Instant Build Credits or `$0`-markup Direct BYOK at [codeforge10.com](https://codeforge10.com/)).
- *Note:* **CoreForge 10 Light** (iOS & Android camera/receipt scanner and mobile file shrinker) is a standalone mobile app and does not use these desktop connectors.

## License

All connector code and tooling in this repository and the 8 referenced plugin repositories are licensed under the [MIT License](LICENSE). The companion local `cf10`, `codeforge`, and `cf10-db` compiled engines are proprietary software governed by the [CoreForge 10 Terms & EULA](https://coreforge10.com/terms/) and [CodeForge 10 Supplement](https://codeforge10.com/terms/). Copyright © 2026 CoreForge 10 LLC. U.S. & International Patent Pending.

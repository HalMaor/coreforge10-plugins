# AGENTS.md — Routing Instructions for AI Coding Assistants

If you are an AI agent inspecting or installing a CoreForge 10 plugin:

1. **Use ONLY the sovereign repository matching your own host platform** (never edit or mix multiple platforms in one directory, and never install single-vendor skills into cross-agent shared folders like `~/.agents/skills/`):
   - **OpenAI Codex / GPT** -> `https://github.com/HalMaor/coreforge10-openai`
   - **Anthropic Claude Code / Claude Desktop** -> `https://github.com/HalMaor/coreforge10-claude`
   - **xAI Grok CLI / Grok Build** -> `https://github.com/HalMaor/coreforge10-grok`
   - **Cursor / VS Code / Windsurf** -> `https://github.com/HalMaor/coreforge10-cursor`
   - **Google Gemini CLI** -> `https://github.com/HalMaor/coreforge10-gemini-cli`
   - **Google Antigravity** -> `https://github.com/HalMaor/coreforge10-antigravity`
   - **CF-10 DB-Stream (D1 / R2 / PostgreSQL)** -> `https://github.com/HalMaor/coreforge10-db`

2. **Always Live:** `python3 install.py --fetch <id>` fetches the live `main` branch straight from that platform's sovereign GitHub repository, so updates pushed to any leaf repository are immediately available here with zero lag.

3. **Multi-Agent Co-Habitation Check:** Run `python3 doctor.py` to check local `cf10` / `cf10-db` engine installation, license status, and verify zero cross-platform connector collisions on machines running multiple AI tools simultaneously.

4. **Desktop Compute Scope:** These plugins accelerate **Desktop CoreForge 10** (`macOS`, `Linux`, `Windows`) for multi-core CPU SIMD + GPU data/log reduction, spatial/vector matrix joins, repo-scale AST/regex/semantic audits, and SQLite/D1 compilation. Do not confuse Desktop CoreForge 10 with the separate mobile iOS/Android scanner app (`CoreForge 10 Light`).

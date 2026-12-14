# 24Flow AI plugins

## Purpose

AI plugins (skills + context) so clients using claude.ai (and Copilot) understand 24Flow's data model and can query/configure it via the Salesforce MCP connector.

## Layout

```
ai/
├── .claude-plugin/
│   └── marketplace.json
├── plugins/
│   ├── 24flow-core/
│   │   ├── .claude-plugin/plugin.json
│   │   └── skills/<skill>/SKILL.md + references/
│   ├── 24flow-factory/
│   │   ├── .claude-plugin/plugin.json
│   │   └── skills/<skill>/SKILL.md + references/
│   ├── 24flow-planning/
│   │   ├── .claude-plugin/plugin.json
│   │   └── skills/<skill>/SKILL.md + references/
│   └── 24flow-checklist/
│       ├── .claude-plugin/plugin.json
│       └── skills/<skill>/SKILL.md + references/
├── tools/          # schema generator, skill lint, version stamp; out/ = dev-only generated schema
└── evals/
    ├── core/
    ├── factory/
    ├── planning/
    └── checklist/
```

## Generated content

Skills are hand-written. Runtime field details come from the org via the Salesforce connector's describe/schema tool. The only generated file in a plugin is `references/object-catalog.md` (object list with purpose and parents). Full object references (`ai/tools/out/`) are dev-only, not shipped, and used by `ai/tools/lint_skills.py` to guard the skills at build time. Never edit generated files.

## Install

### claude.ai (Team/Enterprise)

1. Org owner: Organization settings -> Plugins & skills -> upload plugin zip (`claude/plugins/<plugin>-<version>.zip` from the dist build).
2. Upload `24flow-core` plus the licensed app plugins (`24flow-factory`, `24flow-planning`, `24flow-checklist`). `24flow-core` is required with every app plugin.
3. Set up the Salesforce connector (External Client App, org connector, sandbox/production): `ai/docs/salesforce-mcp-setup.md`.
4. Alternative: upload single skills from `claude/skills/<skill>.zip`. A GitHub marketplace sync (`claude/marketplace/`) is planned.

### GitHub Copilot

Unzip `github-copilot-<version>.zip` into the repository root (`.github/skills/`, `.vscode/mcp.json`; set the External Client App Consumer Key), or copy the skill folders to `~/.copilot/skills/`. Setup: `ai/docs/salesforce-mcp-setup.md`, section "GitHub Copilot".

### Microsoft 365 Copilot / Copilot Studio

`m365-copilot-<version>.zip` holds the skills and the adapter README. The MCP server is registered manually in Copilot Studio (`ai/docs/salesforce-mcp-setup.md`). Skill support: verify; Copilot Studio does not load Agent Skills automatically, so paste the skill text into the agent instructions.

## Versioning

Plugin version = 24Flow package version (currently 1.35.0), stamped from `sfdx-project.json` by `ai/tools/stamp_version.py`.

## Release

1. Run `build.sh`: after pulling the submodules it regenerates the schema (`generate_schema.py --use-head`), lints the skills against it (`lint_skills.py`) and stamps the plugin/marketplace versions from `sfdx-project.json`, then creates the package version. The build aborts if generation or lint fails.
2. Commit `ai/` together with the release.
3. Build the distribution: `python3 ai/tools/build_dist.py [--out ai/dist]`. It runs `stamp_version.py --check` and `lint_skills.py` first (exit 1 on failure) and writes `ai/dist/<version>/` (git-ignored): `claude/plugins/*.zip`, `claude/skills/*.zip`, `claude/marketplace/`, `github-copilot*`, `m365-copilot*`, `SHA256SUMS`. Zips are deterministic: two runs give identical checksums.
4. Upload: the plugin zips to claude.ai (see Install); hand the Copilot zips to customers.
5. CI check: `generate_schema.py --use-head --check`, `lint_skills.py`, `stamp_version.py --check`.

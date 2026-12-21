# 24Flow AI plugin

## Purpose

One Claude plugin so clients on claude.ai (and Copilot adapters) understand 24Flow's data model and can query it via the Salesforce MCP connector (`sobject-reads`). This version is read-only. Writable servers such as SObject Mutations, SObject All or Headless 360 may be supported later, once the skills can change data safely.

## Layout

```
.claude-plugin/
  marketplace.json          # single plugin: 24flow
plugins/
  24flow/                   # the Claude plugin
    .claude-plugin/plugin.json
    LICENSE
    README.md               # client-facing: what it does, setup, troubleshooting
    shared/                 # rules every skill links to (connector, identity, replies, read-only, ...)
      products/             # product notes: overview, fields, status, relations
    skills/
      explain/              # what a term or product means
      production-orders/  timesheets/  incidents-equipment/
      reports/  teams-skills/  capacity/
      planned-work/  checklist-results/  team-status/   # job skills: SKILL.md + reference/recipes.md
evals/                      # behaviour cases (not shipped in the plugin)
tools/                      # schema generator, skill lint, version stamp; out/ = dev-only (24utils = shared package schema)
adapters/
docs/
```

## Generated content

Skills and shared rules are hand-written; nothing generated ships. Runtime field details come from the org via the Salesforce connector's describe/schema tool. Generated object references and catalogs (`tools/out/`) are dev-only and used by the linter. Never edit generated files by hand.

## Install

### claude.ai (Team/Enterprise)

1. Org owner: Organization settings → Plugins & skills → upload `24flow-<version>.zip` from the dist build (or sync marketplace).
2. Salesforce admin: activate **SObject Reads** (not Headless 360 for now) and register Claude as an agent in the **Headless Toolkit** app. Since 8 Dec 2026, manually created External Client Apps can no longer get the `mcp_api` scope for new connections; existing ones work until 8 Dec 2027.
3. Org owner: add a custom connector with the org's Server URL and the agent's Consumer Key.
4. Members connect with their own Salesforce login.

Full steps: `plugins/24flow/README.md` (Setup).

### Claude Code

Add the connector with `claude mcp add --transport http salesforce <SERVER_URL> --client-id <CONSUMER_KEY> --callback-port 53280`, then `/mcp` to sign in. The plugin ships no `.mcp.json`: the Server URL and Consumer Key differ per org. Details: `plugins/24flow/README.md`.

### Local testing (developers)

Without a registered agent, test the skills against a scratch org through the local Salesforce DX MCP server, which uses your `sf` CLI login:

```
claude mcp add salesforce-dx -- npx -y @salesforce/mcp --orgs <ORG_ALIAS> --toolsets data
```

This bypasses the hosted server and its sign-in. Tool names differ (`run_soql_query`, `get_username`), and Salesforce has deprecated the package (forcedotcom/mcp#46).

### GitHub Copilot / M365

See `adapters/` and `docs/salesforce-mcp-setup.md`.

## Versioning

The plugin has its own version (currently 0.1.0), separate from the 24Flow package version. Bump it on every plugin release (skills, shared rules, product notes, manifest), set with `tools/stamp_version.py --version X.Y.Z`. The 24Flow package versions the plugin was written against are recorded in two places: the headline versions in `plugins/24flow/README.md`, and a "Verified against" line at the top of each `plugins/24flow/shared/products/<product>/overview.md`. Update both whenever the product notes are checked against a new package release, and bump the plugin version too.

## Release

1. Optionally regenerate schema (`tools/generate_schema.py --source <package checkout>`), then lint skills, stamp version, build dist (`tools/build_dist.py`).
2. Upload the single `24flow` plugin zip to claude.ai / directory.

## Structure rules

Based on Anthropic's plugins (`claude-for-manufacturing`, `small-business`):

- **Job skills** are named by the job (`timesheets`, `production-orders`, …) and hold job-specific rules in `SKILL.md`, SOQL in `reference/recipes.md`. They link to `shared/README.md` for the Always rules and to `shared/products/<product>/` for the data model.
- **`explain`** catches "what is / what does / how does" questions and leftover data questions no job skill covers.
- `team-status` spans products: status overview or shift handover for vague questions ("how is team X doing").
- Rules every skill needs live once in `plugins/24flow/shared/` and are linked: `../../shared/x.md` from `SKILL.md`, `../../../shared/x.md` from `reference/`. Product notes live in `shared/products/`. Never copy them into a skill.
- Everything stays inside the plugin folder. `tools/build_dist.py` copies `shared/` (including `products/`) into each standalone skill package and rewrites the links.
- Behaviour cases live in repo-root `evals/`, not inside the plugin.

# AI tooling

Dev/build tools for the 24Flow Claude plugin. Python 3 stdlib only. These scripts are not shipped with the plugin.

Plugins ship hand-written skills only. At runtime the agent gets field details from the org (Salesforce connector describe/schema tool). Nothing generated ships: product knowledge is hand-written in `plugins/24flow/shared/products/`. Generated object catalogs live under `tools/out/` and exist to lint the skills.

`tools/out/24utils/` is the schema for the shared 24Utils package (logs, release info, flow integration). It is not a plugin and not a product skill. The old folder name `core` meant the same package.

## generate_schema.py

```
python3 tools/generate_schema.py [--config tools/schema-config.json] --source <source root>
                                 [--use-head] [--ref <repo>=<ref> ...] [--check]
```

| Flag | Effect |
|---|---|
| `--source` | checkout that contains the Salesforce packages (required unless `sourceRoot` is set in the config) |
| (no extra flags) | read the refs from the config (`develop`/`master`) via `git archive` |
| `--use-head` | for every repo read the commit currently checked out (`HEAD`), ignoring config refs |
| `--ref <repo>=<ref>` | override the ref for one repo (repeatable); beats `--use-head` |
| `--check` | generate into a temp dir, compare with the committed output, print differing files, exit 1 on drift / 0 if identical. Writes nothing |

Output is deterministic (no timestamps, all sorted). Never edit generated files.

Per app:
- `tools/out/<app>/objects/<NsApi>.md`, `index.md`, `schema.json` (dev-only, not shipped; `objects/` is wiped and rewritten).
- `tools/out/<app>/catalog.md` (dev-only): API name, label, purpose (object description, 90 chars), parents (lookup/master-detail targets, `*` = master-detail, max 6).

Config (`schema-config.json`): `namespace`; `sourceRoot` (override with `--source`); `apps.<name>.paths` (source dirs, `repo`/`ref` for git reads; `24utils` uses the first non-empty path), `out`, `catalog`; `exclude` (object API names to skip). Expected layout under `--source`: `24factory/force-app`, `schedule4mto/force-app`, `24planner/force-app`, `checklist/force-app`, `24factory/24utils/force-app`. `24vapi` is not scanned.

Lint can run against the committed `tools/out/` without regenerating.

## lint_skills.py

```
python3 tools/lint_skills.py [--json]
```

Scans `plugins/**/*.md` for `sfy24__*__c|r|mdt|e` tokens and `<Object>.<Field>` pairs and validates them against `tools/out/*/schema.json`. Also flags `TimeSheet__c`/`TimeSheetEntry__c` and the former vendor name. Prints `file:line: type: token`; exit 1 on violations, 2 if the schema is missing.

## stamp_version.py

```
python3 tools/stamp_version.py [--check] [--version X.Y.Z] [--sfdx PATH]
```

Writes `version` to every `plugins/*/.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json`. The plugin version is its own (currently 0.1.0), so use `--version X.Y.Z`. `--sfdx` is only for a package checkout (it would stamp the package number, which the plugin does not use). This repo has no `sfdx-project.json`; without `--version` or `--sfdx`, `--check` only verifies that the manifests already agree.

## Build

```
python3 tools/build_dist.py
```

Preflight: `stamp_version.py --check` and `lint_skills.py`. Writes `dist/<version>/`.

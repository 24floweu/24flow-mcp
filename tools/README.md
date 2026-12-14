# AI tooling

Dev/build tools for the 24Flow AI plugins. Python 3 stdlib only.

Plugins ship hand-written skills only. At runtime the agent gets field details from the org (Salesforce connector describe/schema tool). The only generated file that ships is a small `object-catalog.md` per plugin; everything else generated is dev-only under `ai/tools/out/` and exists to lint the skills.

## generate_schema.py

```
python3 ai/tools/generate_schema.py [--config ai/tools/schema-config.json] [--source <source root>]
                                    [--use-head] [--ref <repo>=<ref> ...] [--check]
```

| Flag | Effect |
|---|---|
| (none) | read the refs from the config (`develop`/`master`) via `git archive`; local default |
| `--use-head` | for every repo read the commit currently checked out (`HEAD`), ignoring config refs. Used by `build.sh` |
| `--ref <repo>=<ref>` | override the ref for one repo (repeatable); beats `--use-head` |
| `--check` | generate into a temp dir, compare with the committed output, print differing files, exit 1 on drift / 0 if identical. Writes nothing |

Output is deterministic (no timestamps, all sorted). Never edit generated files.

Per app:
- `ai/tools/out/<app>/objects/<NsApi>.md`, `index.md`, `schema.json` (dev-only, not shipped; `objects/` is wiped and rewritten).
- `ai/plugins/<plugin>/skills/<app>-context/references/object-catalog.md` (shipped): API name, label, purpose (object description, 90 chars), parents (lookup/master-detail targets, `*` = master-detail, max 6).

Config (`schema-config.json`): `namespace`; `sourceRoot` (checkout with the submodules; override with `--source`); `apps.<name>.paths` (source dirs, `repo`/`ref` for git reads; `core` uses the first non-empty path), `out`, `catalog`; `exclude` (object API names to skip). `24vapi` is not scanned.

## lint_skills.py

```
python3 ai/tools/lint_skills.py [--json]
```

Scans `ai/plugins/**/*.md` for `sfy24__*__c|r|mdt|e` tokens and `<Object>.<Field>` pairs and validates them against `ai/tools/out/*/schema.json` (run the generator first). Also flags `TimeSheet__c`/`TimeSheetEntry__c` and the former vendor name. Prints `file:line: type: token`; exit 1 on violations, 2 if the schema is missing.

## stamp_version.py

`python3 ai/tools/stamp_version.py [--check] [--version X.Y.Z]` takes the default package directory's `versionNumber` from `sfdx-project.json` (`1.35.0.NEXT` -> `1.35.0`) and writes it to `version` in every `ai/plugins/*/.claude-plugin/plugin.json` and `ai/.claude-plugin/marketplace.json`. `--check` exits 1 if any version differs.

## Build hook

`build.sh`, after the submodule pulls/rsync and before `sfdx force:package:version:create`: `generate_schema.py --use-head --source <root>` -> `lint_skills.py` -> `stamp_version.py`. A failure in generate or lint aborts the build. Commit `ai/` with the release.

## CI

`generate_schema.py --use-head --source <checkout with submodules> --check`, `lint_skills.py`, `stamp_version.py --check`.

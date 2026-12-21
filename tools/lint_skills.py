#!/usr/bin/env python3
"""Lint hand-written plugin Markdown against the generated schema.

Scans plugins/**/*.md for namespaced Salesforce tokens (sfy24__X__c / __r / __mdt / __e)
and validates them against tools/out/*/schema.json:
  - every token must be a known object, field or relationship name (or a legacyTokens entry
    in schema-config.json: objects that only exist in older package versions)
  - every `<Object>.<Field>` pair must exist on that object
  - mentions of TimeSheet__c / TimeSheetEntry__c (not part of the product) and of the
    former vendor name are flagged

Usage: python3 tools/lint_skills.py [--json]
Exit 1 if any violation is found, 2 if the generated schema is missing.
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "tools" / "out"
PLUGINS = ROOT / "plugins"

TOKEN = r"sfy24__[A-Za-z0-9_]+?__(?:c|r|mdt|e)"
TOKEN_RE = re.compile(r"(?<![A-Za-z0-9_])" + TOKEN + r"(?![A-Za-z0-9_])")
PAIR_RE = re.compile(r"(?<![A-Za-z0-9_])(" + TOKEN + r")\.(" + TOKEN + r")(?![A-Za-z0-9_])")
TIMESHEET_RE = re.compile(r"(?<![A-Za-z0-9_])(?:sfy24__)?TimeSheet(?:Entry)?__c(?![A-Za-z0-9_])")
VENDOR_RE = re.compile("adu" + "re", re.IGNORECASE)


def load_schema():
    objects = {}  # api -> {"names": set of field/rel names}
    all_names = set()
    files = sorted(OUT.glob("*/schema.json"))
    if not files:
        print("ERROR: no generated schema under %s; run tools/generate_schema.py first" % OUT, file=sys.stderr)
        sys.exit(2)
    for f in files:
        data = json.loads(f.read_text(encoding="utf-8"))
        for api, o in data["objects"].items():
            names = objects.setdefault(api, set())
            all_names.add(api)
            for fapi, d in o["fields"].items():
                names.add(fapi)
                all_names.add(fapi)
                for k in ("relationshipName", "childRelationshipName"):
                    if d.get(k):
                        all_names.add(d[k])
                        if k == "relationshipName":
                            names.add(d[k])
            for c in o.get("children", []):
                if c.get("relationship"):
                    objects[api].add(c["relationship"])
                    all_names.add(c["relationship"])
    # Legacy objects/fields (older package versions only), declared in schema-config.json.
    cfg = ROOT / "tools" / "schema-config.json"
    if cfg.is_file():
        legacy = json.loads(cfg.read_text(encoding="utf-8")).get("legacyTokens", {})
        for api, fields in legacy.items():
            if api.startswith("_"):
                continue
            names = objects.setdefault(api, set())
            all_names.add(api)
            names.update(fields)
            all_names.update(fields)
    return objects, all_names


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    args = ap.parse_args()
    objects, all_names = load_schema()
    violations = []
    for f in sorted(PLUGINS.rglob("*.md")):
        rel = f.relative_to(ROOT).as_posix()
        plugin = f.relative_to(PLUGINS).parts[0]
        for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            def add(kind, token):
                violations.append({"plugin": plugin, "file": rel, "line": n, "type": kind, "token": token})
            paired = set()
            for m in PAIR_RE.finditer(line):
                obj, fld = m.group(1), m.group(2)
                paired.add(obj)
                paired.add(fld)
                if obj.endswith("__r"):
                    if obj not in all_names:
                        add("unknown-token", obj)
                    if fld not in all_names:
                        add("unknown-field-on-object", obj + "." + fld)
                    continue
                if obj not in objects:
                    add("unknown-object", obj)
                elif fld not in objects[obj]:
                    add("unknown-field-on-object", obj + "." + fld)
                if fld not in all_names:
                    add("unknown-token", fld)
            for m in TOKEN_RE.finditer(line):
                t = m.group(0)
                if t not in paired and t not in all_names:
                    add("unknown-token", t)
            for m in TIMESHEET_RE.finditer(line):
                add("excluded-object", m.group(0))
            for m in VENDOR_RE.finditer(line):
                add("forbidden-name", m.group(0))
    per = {}
    for v in violations:
        per.setdefault(v["plugin"], {}).setdefault(v["type"], 0)
        per[v["plugin"]][v["type"]] += 1
    if args.json:
        print(json.dumps({"count": len(violations), "perPlugin": per, "violations": violations}, indent=1))
    else:
        for v in violations:
            print("%s:%d: %s: %s" % (v["file"], v["line"], v["type"], v["token"]))
        print("%d violation(s)" % len(violations))
        for p in sorted(per):
            print("  %s: %s" % (p, ", ".join("%s=%d" % (k, c) for k, c in sorted(per[p].items()))))
    return 1 if violations else 0


if __name__ == "__main__":
    sys.exit(main())

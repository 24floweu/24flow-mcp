#!/usr/bin/env python3
"""Stamp the 24Flow package version into the AI plugin manifests.

Reads the default package directory's versionNumber from sfdx-project.json
(e.g. 1.35.0.NEXT -> 1.35.0) and writes it to `version` in every
ai/plugins/*/.claude-plugin/plugin.json and in ai/.claude-plugin/marketplace.json
(metadata.version and each plugin entry). Only the version values are replaced;
formatting and key order are preserved.

Usage: python3 ai/tools/stamp_version.py [--check] [--version X.Y.Z]
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
AI = ROOT / "ai"
VERSION_RE = re.compile(r'("version"\s*:\s*")([^"]*)(")')


def package_version():
    proj = json.loads((ROOT / "sfdx-project.json").read_text(encoding="utf-8"))
    dirs = proj.get("packageDirectories", [])
    d = next((x for x in dirs if x.get("default")), dirs[0] if dirs else None)
    if not d or not d.get("versionNumber"):
        sys.exit("ERROR: no versionNumber in default package directory of sfdx-project.json")
    parts = d["versionNumber"].split(".")[:3]
    if len(parts) < 3 or not all(p.isdigit() for p in parts):
        sys.exit("ERROR: cannot derive X.Y.Z from versionNumber '%s'" % d["versionNumber"])
    return ".".join(parts)


def targets():
    files = sorted(AI.glob("plugins/*/.claude-plugin/plugin.json"))
    files.append(AI / ".claude-plugin" / "marketplace.json")
    return files


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="exit 1 if any version differs; writes nothing")
    ap.add_argument("--version", help="override X.Y.Z instead of reading sfdx-project.json")
    args = ap.parse_args()
    version = args.version or package_version()
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        sys.exit("ERROR: version must be X.Y.Z, got '%s'" % version)
    drift = False
    for f in targets():
        text = f.read_text(encoding="utf-8")
        found = VERSION_RE.findall(text)
        if not found:
            sys.exit("ERROR: no version key in %s" % f.relative_to(ROOT))
        new = VERSION_RE.sub(lambda m: m.group(1) + version + m.group(3), text)
        if new != text:
            drift = True
            if args.check:
                print("differs: %s (%s)" % (f.relative_to(ROOT), ", ".join(sorted({v[1] for v in found}))))
            else:
                f.write_text(new, encoding="utf-8")
                print("stamped %s -> %s" % (f.relative_to(ROOT), version))
    if args.check:
        print("DRIFT: versions differ from %s" % version if drift else "OK: all versions are %s" % version)
        return 1 if drift else 0
    if not drift:
        print("OK: all versions already %s" % version)
    return 0


if __name__ == "__main__":
    sys.exit(main())

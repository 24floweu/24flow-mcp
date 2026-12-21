#!/usr/bin/env python3
"""Stamp the 24Flow package version into the plugin manifests.

Reads the default package directory's versionNumber from sfdx-project.json
(e.g. 1.35.0.NEXT -> 1.35.0) and writes it to `version` in every
plugins/*/.claude-plugin/plugin.json and in .claude-plugin/marketplace.json
(metadata.version and each plugin entry). Only the version values are replaced;
formatting and key order are preserved.

This standalone repo has no Salesforce package checkout, so --version is the
usual way to stamp. --sfdx points at a package project's sfdx-project.json.
Without --version or an sfdx file, --check only verifies that the manifests
already agree with each other.

Usage: python3 tools/stamp_version.py [--check] [--version X.Y.Z] [--sfdx PATH]
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERSION_RE = re.compile(r'("version"\s*:\s*")([^"]*)(")')


def package_version(sfdx_path):
    proj = json.loads(sfdx_path.read_text(encoding="utf-8"))
    dirs = proj.get("packageDirectories", [])
    d = next((x for x in dirs if x.get("default")), dirs[0] if dirs else None)
    if not d or not d.get("versionNumber"):
        sys.exit("ERROR: no versionNumber in default package directory of %s" % sfdx_path)
    parts = d["versionNumber"].split(".")[:3]
    if len(parts) < 3 or not all(p.isdigit() for p in parts):
        sys.exit("ERROR: cannot derive X.Y.Z from versionNumber '%s'" % d["versionNumber"])
    return ".".join(parts)


def targets():
    files = sorted(ROOT.glob("plugins/*/.claude-plugin/plugin.json"))
    files.append(ROOT / ".claude-plugin" / "marketplace.json")
    return files


def manifest_versions():
    versions = []
    for f in targets():
        if not f.is_file():
            sys.exit("ERROR: missing %s" % f.relative_to(ROOT))
        found = VERSION_RE.findall(f.read_text(encoding="utf-8"))
        if not found:
            sys.exit("ERROR: no version key in %s" % f.relative_to(ROOT))
        versions.extend(v[1] for v in found)
    return versions


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="exit 1 if any version differs; writes nothing")
    ap.add_argument("--version", help="override X.Y.Z instead of reading sfdx-project.json")
    ap.add_argument("--sfdx", help="path to sfdx-project.json (default: ./sfdx-project.json if present)")
    args = ap.parse_args()

    sfdx = Path(args.sfdx).resolve() if args.sfdx else ROOT / "sfdx-project.json"
    version = args.version
    if not version and sfdx.is_file():
        version = package_version(sfdx)

    if not version:
        current = manifest_versions()
        unique = sorted(set(current))
        if args.check:
            if len(unique) == 1:
                print("OK: all versions are %s (no sfdx-project.json; manifests agree)" % unique[0])
                return 0
            print("DRIFT: manifests disagree: %s" % ", ".join(unique))
            return 1
        sys.exit("ERROR: pass --version X.Y.Z or --sfdx <sfdx-project.json>; this repo has no Salesforce package file")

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

#!/usr/bin/env python3
"""Build the 24Flow AI plugin distribution (deterministic zips).

Usage: python3 ai/tools/build_dist.py [--out ai/dist]

1. Preflight: stamp_version.py --check and lint_skills.py (abort with exit 1 on failure).
2. Writes <out>/<version>/ (version = ai/.claude-plugin/marketplace.json metadata.version):
   claude/plugins/<plugin>-<version>.zip   plugin zips (claude.ai Organization settings upload)
   claude/skills/<skill>.zip               one zip per skill (root folder = skill name)
   claude/marketplace/                     copy of .claude-plugin + plugins (for a GitHub marketplace repo)
   github-copilot/ + github-copilot-<version>.zip
   m365-copilot/   + m365-copilot-<version>.zip
   SHA256SUMS
Zips are reproducible: sorted entries, fixed timestamp, fixed permissions.
"""
import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
AI = ROOT / "ai"
TOOLS = AI / "tools"
PLUGINS = AI / "plugins"
ADAPTERS = AI / "adapters"
FIXED_TIME = (1980, 1, 1, 0, 0, 0)
EXCLUDE_NAMES = {".DS_Store", "__pycache__"}


def excluded(path):
    return any(p in EXCLUDE_NAMES for p in path.parts) or path.suffix == ".pyc"


def files_under(base):
    """Sorted list of (relative posix path, absolute Path) for all files under base."""
    out = []
    for p in base.rglob("*"):
        rel = p.relative_to(base)
        if p.is_file() and not excluded(rel):
            out.append((rel.as_posix(), p))
    return sorted(out)


def write_zip(zip_path, entries):
    """entries: iterable of (arcname, source Path). Deterministic."""
    zip_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for arc, src in sorted(entries, key=lambda e: e[0]):
            zi = zipfile.ZipInfo(arc, FIXED_TIME)
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.create_system = 3
            zi.external_attr = 0o644 << 16
            z.writestr(zi, src.read_bytes(), compresslevel=9)


def copy_tree(src, dst):
    for rel, p in files_under(src):
        t = dst / rel
        t.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(p, t)


def preflight():
    for label, cmd in (("stamp_version --check", [sys.executable, str(TOOLS / "stamp_version.py"), "--check"]),
                       ("lint_skills", [sys.executable, str(TOOLS / "lint_skills.py")])):
        r = subprocess.run(cmd, cwd=str(ROOT))
        if r.returncode != 0:
            print("ERROR: preflight failed: %s (exit %d); aborting, nothing built" % (label, r.returncode), file=sys.stderr)
            sys.exit(1)


def skill_name(skill_md):
    m = re.search(r"^name:\s*(\S+)\s*$", skill_md.read_text(encoding="utf-8"), re.M)
    return m.group(1).strip("\"'") if m else None


def collect_skills():
    skills = {}  # name -> dir
    for sd in sorted(PLUGINS.glob("*/skills/*")):
        if not (sd / "SKILL.md").is_file():
            continue
        if sd.name in skills:
            sys.exit("ERROR: duplicate skill folder name '%s'" % sd.name)
        n = skill_name(sd / "SKILL.md")
        if n != sd.name:
            sys.exit("ERROR: %s: frontmatter name '%s' != folder name '%s'" % (sd.relative_to(ROOT), n, sd.name))
        skills[sd.name] = sd
    return skills


GH_README = """# 24Flow skills for GitHub Copilot

Version %(v)s. Agent Skills for the 24Flow product suite plus the Salesforce MCP server config.

## Contents

- `.github/skills/<skill>/` all 24Flow skills (core, factory, planning, checklist)
- `.vscode/mcp.json` Salesforce MCP server (replace `YOUR_EXTERNAL_CLIENT_APP_CONSUMER_KEY` with the Consumer Key of your External Client App)

## Install

Per repository: copy `.github/` and `.vscode/` into the repository root (merge `.vscode/mcp.json` if one exists) and commit.

Per user (all repositories): copy the folders inside `.github/skills/` to `~/.copilot/skills/`.

Always install `24flow-context` and `24flow-identity` (24Flow core) together with the app skills.

## Salesforce MCP setup

External Client App, OAuth and sandbox/production values: `ai/docs/salesforce-mcp-setup.md`, section "GitHub Copilot" (in the 24Flow repository).
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=str(AI / "dist"), help="output root (default ai/dist)")
    args = ap.parse_args()

    preflight()

    version = json.loads((AI / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))["metadata"]["version"]
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        sys.exit("ERROR: bad marketplace version '%s'" % version)
    plugins = sorted(p for p in PLUGINS.iterdir() if (p / ".claude-plugin" / "plugin.json").is_file())
    if not plugins:
        sys.exit("ERROR: no plugins found")
    skills = collect_skills()

    out = Path(args.out)
    if not out.is_absolute():
        out = ROOT / out
    dist = out / version
    if dist.exists():
        shutil.rmtree(dist)
    dist.mkdir(parents=True)
    zips = []

    # a. plugin zips
    for p in plugins:
        z = dist / "claude" / "plugins" / ("%s-%s.zip" % (p.name, version))
        write_zip(z, [(rel, src) for rel, src in files_under(p)])
        zips.append(z)

    # b. per-skill zips
    for name, sd in skills.items():
        z = dist / "claude" / "skills" / ("%s.zip" % name)
        write_zip(z, [("%s/%s" % (name, rel), src) for rel, src in files_under(sd)])
        zips.append(z)

    # c. marketplace copy
    mk = dist / "claude" / "marketplace"
    copy_tree(AI / ".claude-plugin", mk / ".claude-plugin")
    copy_tree(PLUGINS, mk / "plugins")

    # d. GitHub Copilot
    gh = dist / "github-copilot"
    for name, sd in skills.items():
        copy_tree(sd, gh / ".github" / "skills" / name)
    (gh / ".vscode").mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ADAPTERS / "github-copilot" / "mcp.json", gh / ".vscode" / "mcp.json")
    (gh / "README.md").write_text(GH_README % {"v": version}, encoding="utf-8")
    z = dist / ("github-copilot-%s.zip" % version)
    write_zip(z, files_under(gh))
    zips.append(z)

    # e. M365 Copilot
    m3 = dist / "m365-copilot"
    for name, sd in skills.items():
        copy_tree(sd, m3 / "skills" / name)
    shutil.copyfile(ADAPTERS / "m365-copilot" / "README.md", m3 / "README.md")
    z = dist / ("m365-copilot-%s.zip" % version)
    write_zip(z, files_under(m3))
    zips.append(z)

    # f. checksums
    lines = []
    for z in sorted(zips, key=lambda x: x.relative_to(dist).as_posix()):
        lines.append("%s  %s" % (hashlib.sha256(z.read_bytes()).hexdigest(), z.relative_to(dist).as_posix()))
    (dist / "SHA256SUMS").write_text("\n".join(lines) + "\n", encoding="utf-8")

    print("built %s: %d plugins, %d skills, %d zips" % (dist, len(plugins), len(skills), len(zips)))
    return 0


if __name__ == "__main__":
    sys.exit(main())

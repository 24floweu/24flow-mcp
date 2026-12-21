#!/usr/bin/env python3
"""Deterministic schema-reference generator for the 24Flow 2GP managed package.

Reads SFDX source (read-only), writes per-app Markdown object references,
index.md and schema.json to tools/out/<app>/ (dev-only; NOT shipped; used by
lint_skills.py), plus one small object catalog per app (tools/out/<app>/catalog.md, dev-only). No timestamps; all output sorted, byte-identical
across runs for identical source.

Usage: python3 tools/generate_schema.py [--config tools/schema-config.json]
           [--source <root>] [--use-head] [--ref <repo>=<ref> ...] [--check]

  --use-head        read the commit currently checked out in every repo (HEAD),
                    ignoring config refs (used by build.sh)
  --ref repo=ref    override the ref for one repo (repeatable; beats --use-head)
  --check           generate into a temp dir, compare with committed output,
                    print differing files, exit 1 on drift; writes nothing
"""
import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import tarfile
import io
import os
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

GENERATOR = "tools/generate_schema.py"
UTILS_APP = "24utils"
KIND_ORDER = ["Custom Object", "Standard Object extension", "Custom Metadata Type",
              "Platform Event", "Custom Setting"]
CUSTOM_SUFFIXES = ("__c", "__mdt", "__e", "__r", "__b", "__x")
IGNORE_PARTS = ("/node_modules/", "/bryntumDemo/", "/.sfdx/", "/test/")

WARNINGS = []


def warn(msg):
    WARNINGS.append(msg)
    print("WARNING: " + msg, file=sys.stderr)


# ---------------------------------------------------------------- XML helpers
def parse_xml(path):
    try:
        root = ET.parse(path).getroot()
    except Exception as exc:  # noqa: BLE001
        warn("cannot parse %s: %s" % (path, exc))
        return None
    for el in root.iter():
        if isinstance(el.tag, str) and "}" in el.tag:
            el.tag = el.tag.split("}", 1)[1]
    return root


def txt(el, tag, default=None):
    if el is None:
        return default
    child = el.find(tag)
    if child is None or child.text is None:
        return default
    return child.text.strip()


def flag(el, tag):
    return txt(el, tag) == "true"


# ----------------------------------------------------------------- naming
def sortkey(s):
    return (s.lower(), s)


def with_ns(name, ns):
    """Prefix a custom API name with the namespace (idempotent)."""
    if not name or not ns:
        return name
    if name.endswith(CUSTOM_SUFFIXES) and name.count("__") == 1:
        return "%s__%s" % (ns, name)
    return name


def is_custom_object(name):
    return name.endswith(("__c", "__mdt", "__e", "__b", "__x"))


def rel_forward(field_raw):
    """Forward relationship name derived from the lookup field API name."""
    if field_raw.endswith("__c"):
        return field_raw[:-3] + "__r"
    return field_raw


def trunc(s, n=160):
    if s is None:
        return ""
    s = " ".join(s.split())
    return s if len(s) <= n else s[: n - 1].rstrip() + "\u2026"


def esc(s):
    return (s or "").replace("|", "\\|").replace("\n", " ")


# ------------------------------------------------------------------- git
def git(path, *args):
    try:
        out = subprocess.run(["git", "-C", str(path)] + list(args), capture_output=True,
                             text=True, check=True).stdout.strip()
        return out
    except Exception:  # noqa: BLE001
        return None


def find_repo_dir(path, stop):
    """Walk upward from path until a directory with a .git entry is found."""
    p = path
    while True:
        if (p / ".git").exists():
            return p
        if p == stop or p.parent == p:
            return stop
        p = p.parent


def find_namespace(path, stop):
    p = path
    while True:
        cand = p / "sfdx-project.json"
        if cand.exists():
            try:
                ns = json.loads(cand.read_text(encoding="utf-8")).get("namespace")
                if ns:
                    return ns
            except Exception:  # noqa: BLE001
                pass
        if p == stop or p.parent == p:
            return None
        p = p.parent


# ---------------------------------------------------------------- scanning
def has_content(path):
    return path.is_dir() and any(path.rglob("*-meta.xml"))


def ignored(path):
    s = str(path).replace("\\", "/") + "/"
    return any(part in s for part in IGNORE_PARTS)


def scan_global_value_sets(roots, is_utils):
    gvs = {}
    for root in roots:
        for f in sorted(root.rglob("*.globalValueSet-meta.xml")):
            rel = "/" + f.relative_to(root).as_posix()
            if ignored(Path(rel)) or (not is_utils and "/24utils/" in rel.lower()):
                continue
            name = f.name[: -len(".globalValueSet-meta.xml")]
            x = parse_xml(f)
            if x is None:
                continue
            vals = []
            for cv in x.findall("customValue"):
                if txt(cv, "isActive") == "false":
                    continue
                vals.append((txt(cv, "fullName", ""), txt(cv, "label", "")))
            gvs.setdefault(name, {"values": vals, "restricted": False})
    return gvs


def parse_field(path, gvs_lookup):
    x = parse_xml(path)
    if x is None:
        return None
    raw = path.name[: -len(".field-meta.xml")]
    f = {
        "raw": raw,
        "label": txt(x, "label", raw),
        "type": txt(x, "type", ""),
        "required": flag(x, "required"),
        "externalId": flag(x, "externalId"),
        "unique": flag(x, "unique"),
        "length": txt(x, "length"),
        "precision": txt(x, "precision"),
        "scale": txt(x, "scale"),
        "referenceTo": txt(x, "referenceTo"),
        "relationshipName": txt(x, "relationshipName"),
        "formula": txt(x, "formula"),
        "defaultValue": txt(x, "defaultValue"),
        "help": txt(x, "inlineHelpText") or txt(x, "description"),
        "summarizedField": txt(x, "summarizedField"),
        "summaryForeignKey": txt(x, "summaryForeignKey"),
        "summaryOperation": txt(x, "summaryOperation"),
        "picklist": None,
        "gvs": None,
        "restricted": False,
        "controllingField": None,
        "defaultPick": [],
    }
    vs = x.find("valueSet")
    if vs is not None:
        f["restricted"] = flag(vs, "restricted")
        f["controllingField"] = txt(vs, "controllingField")
        gname = txt(vs, "valueSetName")
        vals = []
        if gname:
            f["gvs"] = gname
        vsd = vs.find("valueSetDefinition")
        if vsd is not None:
            for v in vsd.findall("value"):
                if txt(v, "isActive") == "false":
                    continue
                vals.append((txt(v, "fullName", ""), txt(v, "label", "")))
                if flag(v, "default"):
                    f["defaultPick"].append(txt(v, "fullName", ""))
        f["picklist"] = vals
    else:
        legacy = x.find("picklist")
        if legacy is not None:
            vals = []
            for v in legacy.findall("picklistValues"):
                vals.append((txt(v, "fullName", ""), txt(v, "label", txt(v, "fullName", ""))))
                if flag(v, "default"):
                    f["defaultPick"].append(txt(v, "fullName", ""))
            f["picklist"] = vals
    return f


def scan_object_dir(objdir, gvs_lookup):
    raw = objdir.name
    o = {"raw": raw, "hasMeta": False, "label": raw, "kind": None, "sharing": None,
         "externalSharing": None, "description": None, "nameField": None,
         "fields": {}, "validationRules": [], "recordTypes": [], "fieldSets": [],
         "customSettingsType": None}
    meta = objdir / (raw + ".object-meta.xml")
    if meta.exists():
        x = parse_xml(meta)
        if x is not None:
            o["hasMeta"] = True
            o["label"] = txt(x, "label", raw)
            o["description"] = txt(x, "description")
            o["sharing"] = txt(x, "sharingModel")
            o["externalSharing"] = txt(x, "externalSharingModel")
            o["customSettingsType"] = txt(x, "customSettingsType")
            nf = x.find("nameField")
            if nf is not None:
                o["nameField"] = {"label": txt(nf, "label", ""), "type": txt(nf, "type", ""),
                                  "displayFormat": txt(nf, "displayFormat")}
    if o["customSettingsType"]:
        o["kind"] = "Custom Setting"
    elif raw.endswith("__mdt"):
        o["kind"] = "Custom Metadata Type"
    elif raw.endswith("__e"):
        o["kind"] = "Platform Event"
    elif is_custom_object(raw):
        o["kind"] = "Custom Object"
    else:
        o["kind"] = "Standard Object extension"
    fdir = objdir / "fields"
    if fdir.is_dir():
        for fp in sorted(fdir.glob("*.field-meta.xml")):
            f = parse_field(fp, gvs_lookup)
            if f:
                o["fields"].setdefault(f["raw"], f)
    vdir = objdir / "validationRules"
    if vdir.is_dir():
        for vp in sorted(vdir.glob("*.validationRule-meta.xml")):
            x = parse_xml(vp)
            if x is None:
                continue
            o["validationRules"].append({
                "name": vp.name[: -len(".validationRule-meta.xml")],
                "active": txt(x, "active") != "false",
                "errorMessage": trunc(txt(x, "errorMessage"), 160)})
    rdir = objdir / "recordTypes"
    if rdir.is_dir():
        for rp in sorted(rdir.glob("*.recordType-meta.xml")):
            o["recordTypes"].append(rp.name[: -len(".recordType-meta.xml")])
    sdir = objdir / "fieldSets"
    if sdir.is_dir():
        for sp in sorted(sdir.glob("*.fieldSet-meta.xml")):
            o["fieldSets"].append(sp.name[: -len(".fieldSet-meta.xml")])
    return o


def merge_object(dst, src):
    if not dst["hasMeta"] and src["hasMeta"]:
        for k in ("hasMeta", "label", "kind", "sharing", "externalSharing", "description",
                  "nameField", "customSettingsType"):
            dst[k] = src[k]
    for k, v in src["fields"].items():
        dst["fields"].setdefault(k, v)
    for k in ("validationRules", "recordTypes", "fieldSets"):
        have = {json.dumps(i, sort_keys=True) for i in dst[k]}
        for i in src[k]:
            if json.dumps(i, sort_keys=True) not in have:
                dst[k].append(i)


def materialize_ref(source_root, entry, tmpdir):
    """Extract path from a git ref into tmpdir. Returns (root, repo_rel, ref, sha, ns_root)."""
    repo_rel = entry.get("repo", ".")
    repo_dir = (source_root / repo_rel).resolve()
    ref = entry["ref"]
    sub = entry["path"]
    if repo_rel != "." and sub.startswith(repo_rel.rstrip("/") + "/"):
        sub = sub[len(repo_rel.rstrip("/")) + 1:]
    sha = git(repo_dir, "rev-parse", "--verify", "--quiet", "--short", ref + "^{commit}")
    if not sha:
        sys.exit("ERROR: ref '%s' not found in %s (no fetch is attempted)" % (ref, repo_dir))
    dest = Path(tmpdir) / repo_rel.replace("/", "_")
    dest.mkdir(parents=True, exist_ok=True)
    for item in (sub, "sfdx-project.json"):
        proc = subprocess.run(["git", "-C", str(repo_dir), "archive", "--format=tar", ref, "--", item],
                              capture_output=True)
        if proc.returncode != 0:
            if item == "sfdx-project.json":
                continue
            sys.exit("ERROR: git archive %s -- %s failed in %s: %s" % (ref, item, repo_dir, proc.stderr.decode().strip()))
        with tarfile.open(fileobj=io.BytesIO(proc.stdout)) as tf:
            tf.extractall(dest)
    return dest / sub, repo_rel, ref, sha, dest


def resolve_entry(p, source_root, use_head, overrides):
    """Return a path entry dict, with 'ref' set when it must be read from git.

    Returns None when the entry has to be skipped (use-head/override requested
    for a working-tree path that is not populated).
    """
    entry = dict(p) if isinstance(p, dict) else {"path": p}
    repo = entry.get("repo")
    if repo is None and not entry.get("ref"):
        wt = source_root / entry["path"]
        if not (use_head or overrides):
            return entry
        if not has_content(wt):
            return None
        repo_dir = find_repo_dir(wt, source_root)
        repo = repo_dir.relative_to(source_root).as_posix() if repo_dir != source_root else "."
        entry["repo"] = repo
    repo = entry.get("repo", ".")
    if repo in overrides:
        entry["ref"] = overrides[repo]
    elif use_head:
        entry["ref"] = "HEAD"
    return entry


def scan_app(app, cfg, source_root, repo_root, exclude, gvs_global, tmpdir, use_head=False, overrides=None):
    is_utils = app == UTILS_APP
    existing = []
    meta = {}  # root -> (repo_rel, ref, sha, ns_root)
    for p in cfg["paths"]:
        p = resolve_entry(p, source_root, use_head, overrides or {})
        if p is None:
            continue
        if isinstance(p, dict) and p.get("ref"):
            pp, rrel, ref, sha, nsroot = materialize_ref(source_root, p, tmpdir)
            meta[pp] = (rrel, ref, sha, nsroot)
        else:
            pstr = p["path"] if isinstance(p, dict) else p
            pp = Path(pstr) if Path(pstr).is_absolute() else source_root / pstr
        if has_content(pp):
            existing.append(pp)
            if is_utils:
                break  # first existing non-empty path only
    result = {"paths": existing, "objects": {}, "namespace": None, "repos": {}}
    if not existing:
        warn("app %s: no non-empty source path among %s" % (app, cfg["paths"]))
        return result
    gvs = scan_global_value_sets(existing, is_utils)
    result["gvs"] = gvs
    for gname, g in gvs.items():
        gvs_global.setdefault(gname, g)
    for root in existing:
        if root in meta:
            rel, ref, sha, nsroot = meta[root]
            result["repos"][rel] = {"commit": sha, "ref": ref}
            if is_utils and result["namespace"] is None:
                result["namespace"] = find_namespace(root, nsroot)
        else:
            repo_dir = find_repo_dir(root, source_root)
            rel = repo_dir.relative_to(source_root).as_posix() if repo_dir != source_root else "."
            sha = git(repo_dir, "rev-parse", "--short", "HEAD")
            branch = git(repo_dir, "rev-parse", "--abbrev-ref", "HEAD")
            result["repos"][rel] = {"commit": sha or "unknown", "ref": "working tree (%s)" % (branch or "unknown")}
            if is_utils and result["namespace"] is None:
                result["namespace"] = find_namespace(root, source_root)
        for d in sorted(root.rglob("objects")):
            if not d.is_dir():
                continue
            rel_d = "/" + d.relative_to(root).as_posix() + "/"
            if ignored(Path(rel_d)):
                continue
            if not is_utils and "/24utils/" in rel_d.lower():
                continue
            for od in sorted(d.iterdir()):
                if not od.is_dir() or od.name in exclude:
                    continue
                o = scan_object_dir(od, gvs)
                if od.name in result["objects"]:
                    merge_object(result["objects"][od.name], o)
                else:
                    result["objects"][od.name] = o
    return result


# ------------------------------------------------------------ build output
class Ctx:
    def __init__(self, cfg_ns, scans):
        self.cfg_ns = cfg_ns
        self.scans = scans
        self.utils_ns = scans[UTILS_APP]["namespace"] if UTILS_APP in scans else None
        self.utils_unknown = UTILS_APP in scans and scans[UTILS_APP]["paths"] and self.utils_ns is None

    def app_ns(self, app):
        return self.utils_ns if app == UTILS_APP else self.cfg_ns

    def target(self, raw, from_app):
        """Namespaced API name of an object referenced from from_app."""
        if not is_custom_object(raw):
            return raw
        order = [from_app] + ([UTILS_APP] if from_app != UTILS_APP else []) + sorted(
            a for a in self.scans if a not in (from_app, UTILS_APP))
        for a in order:
            if a in self.scans and raw in self.scans[a]["objects"]:
                return with_ns(raw, self.app_ns(a))
        return with_ns(raw, self.cfg_ns)


def pick_list(f, gvs_app, gvs_global):
    """Return (values[(api,label)], gvsName|None)."""
    if f["picklist"] is None:
        return None, None
    vals = list(f["picklist"])
    g = f["gvs"]
    if g and not vals:
        src = gvs_app.get(g) or gvs_global.get(g)
        if src:
            vals = list(src["values"])
        else:
            warn("global value set %s not found (field %s)" % (g, f["raw"]))
    return vals, g


def fmt_val(api, label):
    s = "`%s`" % api
    if label and label != api:
        s += " (%s)" % label
    return s


def build_app(app, scan, ctx, gvs_global):
    ns = ctx.app_ns(app)
    gvs_app = scan.get("gvs", {})
    objs = {}
    for raw, o in scan["objects"].items():
        api = with_ns(raw, ns)
        fields = {}
        for fraw, f in o["fields"].items():
            fapi = with_ns(fraw, ns)
            t = f["type"]
            d = {"label": f["label"], "type": t}
            details = []
            if f["formula"] is not None:
                d["type"] = "Formula"
                d["formulaReturns"] = t
                details.append("formula (returns %s)" % t)
            elif t == "Summary":
                d["type"] = "Rollup Summary"
                op = f["summaryOperation"] or "?"
                sf = f["summarizedField"]
                fk = f["summaryForeignKey"]
                def nsdot(v):
                    if not v:
                        return v
                    parts = v.split(".")
                    parts = [ctx.target(parts[0], app)] + [with_ns(p, ns) for p in parts[1:]]
                    return ".".join(parts)
                s = "rollup %s" % op
                if sf:
                    s += " of %s" % nsdot(sf)
                if fk:
                    s += " via %s" % nsdot(fk)
                details.append(s)
                d["rollup"] = {"operation": op, "summarizedField": nsdot(sf),
                               "foreignKey": nsdot(fk)}
            elif t in ("Lookup", "MasterDetail", "MetadataRelationship"):
                tgt = ctx.target(f["referenceTo"], app) if f["referenceTo"] else None
                rel = with_ns(rel_forward(fraw), ns)
                crel = with_ns(f["relationshipName"] + "__r", ns) if f["relationshipName"] else None
                d["referenceTo"] = tgt
                d["relationshipName"] = rel
                if crel:
                    d["childRelationshipName"] = crel
                s = "%s \u2192 %s (relationship %s%s)" % (
                    "MD" if t == "MasterDetail" else ("Metadata rel" if t == "MetadataRelationship" else "Lookup"),
                    tgt, rel, "; child relationship %s" % crel if crel else "")
                if f["referenceTo"] in ctx.exclude:
                    s += " (excluded: not part of product)"
                    d["targetExcluded"] = True
                details.append(s)
            elif t in ("Picklist", "MultiselectPicklist"):
                vals, g = pick_list(f, gvs_app, gvs_global)
                vals = vals or []
                d["picklist"] = [v[0] for v in vals]
                if any(v[1] and v[1] != v[0] for v in vals):
                    d["picklistLabels"] = {v[0]: v[1] for v in vals if v[1] and v[1] != v[0]}
                if f["restricted"]:
                    d["restricted"] = True
                if g:
                    d["globalValueSet"] = with_ns(g, ns)
                bits = []
                if g:
                    bits.append("global value set `%s`" % with_ns(g, ns))
                if f["restricted"]:
                    bits.append("restricted")
                if f["controllingField"]:
                    bits.append("controlled by %s" % with_ns(f["controllingField"], ns))
                bits.append("values: " + (", ".join(fmt_val(*v) for v in vals) if vals else "(none)"))
                if f["defaultPick"]:
                    bits.append("default %s" % ", ".join("`%s`" % v for v in f["defaultPick"]))
                details.append("; ".join(bits))
            elif t in ("Text", "TextArea", "LongTextArea", "Html", "EncryptedText"):
                if f["length"]:
                    details.append("length %s" % f["length"])
            elif t in ("Number", "Currency", "Percent"):
                if f["precision"]:
                    details.append("precision %s, scale %s" % (f["precision"], f["scale"] or "0"))
            if f["formula"] is not None and f["precision"]:
                details.append("precision %s, scale %s" % (f["precision"], f["scale"] or "0"))
            if f["required"] or t == "MasterDetail":
                if f["required"]:
                    d["required"] = True
                if f["required"]:
                    details.append("required")
            if f["externalId"]:
                d["externalId"] = True
                details.append("externalId")
            if f["unique"]:
                d["unique"] = True
                details.append("unique")
            if f["defaultValue"] is not None and f["formula"] is None and t not in ("Picklist", "MultiselectPicklist"):
                details.append("default `%s`" % trunc(f["defaultValue"], 80))
            if f["help"]:
                details.append("help: %s" % trunc(f["help"]))
            d["details"] = "; ".join(details)
            fields[fapi] = d
        nf = o["nameField"]
        objs[api] = {
            "raw": raw, "label": o["label"], "kind": o["kind"], "sharing": o["sharing"],
            "externalSharing": o["externalSharing"], "description": o["description"],
            "nameField": nf, "fields": fields, "validationRules": o["validationRules"],
            "recordTypes": sorted(o["recordTypes"], key=sortkey),
            "fieldSets": sorted(o["fieldSets"], key=sortkey),
            "hasMeta": o["hasMeta"],
        }
    return objs


def compute_children(built, scans, ctx):
    """children[targetNsApi] -> sorted list of dicts (all apps)."""
    children = {}
    for app, objs in built.items():
        ns = ctx.app_ns(app)
        for capi, o in objs.items():
            for fapi, d in o["fields"].items():
                tgt = d.get("referenceTo")
                if tgt and d["type"] in ("Lookup", "MasterDetail"):
                    children.setdefault(tgt, []).append({
                        "object": capi, "field": fapi, "type": d["type"],
                        "relationship": d.get("childRelationshipName")})
    for k in children:
        seen = set()
        out = []
        for c in sorted(children[k], key=lambda c: (c["object"].lower(), c["field"].lower(), c["object"], c["field"])):
            key = (c["object"], c["field"])
            if key not in seen:
                seen.add(key)
                out.append({kk: vv for kk, vv in c.items() if vv is not None})
        children[k] = out
    return children


def render_object(app, api, o, children):
    L = []
    L.append("# %s (%s)" % (o["label"], api))
    L.append("")
    L.append("- App: %s" % app)
    L.append("- Kind: %s" % o["kind"] + (" (%s)" % "no object-meta in this app" if not o["hasMeta"] and o["kind"] == "Standard Object extension" else ""))
    if o["sharing"] or o["externalSharing"]:
        s = o["sharing"] or "n/a"
        if o["externalSharing"]:
            s += " (external: %s)" % o["externalSharing"]
        L.append("- Sharing model: %s" % s)
    if o["description"]:
        L.append("- Description: %s" % trunc(o["description"], 400))
    nf = o["nameField"]
    if nf:
        s = "%s (%s" % (nf["label"], nf["type"])
        if nf.get("displayFormat"):
            s += ", format %s" % nf["displayFormat"]
        L.append("- Name field: %s)" % s)
    L.append("")
    L.append("## Fields (%d)" % len(o["fields"]))
    L.append("")
    if o["fields"]:
        L.append("| API name | Label | Type | Details |")
        L.append("|---|---|---|---|")
        for fapi in sorted(o["fields"], key=sortkey):
            d = o["fields"][fapi]
            L.append("| %s | %s | %s | %s |" % (esc(fapi), esc(d["label"]), esc(d["type"]), esc(d["details"])))
    else:
        L.append("(none)")
    L.append("")
    L.append("## Child relationships")
    L.append("")
    ch = children.get(api, [])
    if ch:
        for c in ch:
            s = "- %s.%s" % (c["object"], c["field"])
            if c.get("type") == "MasterDetail":
                s += " (MD)"
            if c.get("relationship"):
                s += " (relationship `%s`)" % c["relationship"]
            L.append(s)
    else:
        L.append("(none)")
    L.append("")
    L.append("## Validation rules")
    L.append("")
    if o["validationRules"]:
        for v in sorted(o["validationRules"], key=lambda v: sortkey(v["name"])):
            L.append("- %s (%s): %s" % (v["name"], "active" if v["active"] else "inactive", v["errorMessage"]))
    else:
        L.append("(none)")
    L.append("")
    L.append("## Record types")
    L.append("")
    L.extend(["- %s" % r for r in o["recordTypes"]] or ["(none)"])
    L.append("")
    L.append("## Field sets")
    L.append("")
    L.extend(["- %s" % r for r in o["fieldSets"]] or ["(none)"])
    L.append("")
    return "\n".join(L)


def render_index(app, ns, objs, repos, ns_note):
    commits = "; ".join("%s @ %s (%s)" % (r, v["commit"], v["ref"]) for r, v in sorted(repos.items()))
    L = []
    L.append("<!-- GENERATED by %s from %s \u2014 do not edit -->" % (GENERATOR, commits))
    L.append("")
    L.append("# Schema reference: %s" % app)
    L.append("")
    L.append("> GENERATED by %s from %s \u2014 do not edit. Regenerated by build.sh on every package build." % (GENERATOR, commits))
    L.append("")
    L.append("- Namespace: %s" % (ns if ns else "unknown"))
    if ns_note:
        L.append("- %s" % ns_note)
    L.append("- Objects: %d" % len(objs))
    L.append("- Source repositories:")
    for r, v in sorted(repos.items()):
        L.append("  - `%s`: commit `%s`, ref `%s`" % (r, v["commit"], v["ref"]))
    L.append("- Per-object detail: `objects/<ApiName>.md`")
    L.append("")
    for kind in KIND_ORDER:
        group = sorted((a for a, o in objs.items() if o["kind"] == kind), key=sortkey)
        if not group:
            continue
        L.append("## %s (%d)" % (kind, len(group)))
        L.append("")
        L.append("| API name | Label | Fields | Description |")
        L.append("|---|---|---|---|")
        for a in group:
            o = objs[a]
            desc = trunc(o["description"], 120) if o["description"] else ""
            L.append("| [%s](objects/%s.md) | %s | %d | %s |" % (a, a, esc(o["label"]), len(o["fields"]), esc(desc)))
        L.append("")
    return "\n".join(L)


def short_name(api, ns):
    n = api
    if ns and n.startswith(ns + "__"):
        n = n[len(ns) + 2:]
    for suf in CUSTOM_SUFFIXES:
        if n.endswith(suf):
            n = n[: -len(suf)]
            break
    return n


def render_catalog(app, ns, objs, repos, exclude):
    commits = "; ".join("%s@%s" % (r, v["commit"]) for r, v in sorted(repos.items()))
    L = ["<!-- GENERATED by %s from %s \u2014 do not edit -->" % (GENERATOR, commits), "",
         "# Object catalog: %s" % app, "",
         "Field details: describe the object in the org with the Salesforce connector's schema tool.", ""]
    for kind in KIND_ORDER:
        group = sorted((a for a, o in objs.items() if o["kind"] == kind), key=sortkey)
        if not group:
            continue
        L.append("## %s" % kind)
        L.append("")
        L.append("| API name | Label | Purpose | Parents |")
        L.append("|---|---|---|---|")
        for a in group:
            o = objs[a]
            parents = {}
            for d in o["fields"].values():
                if d.get("type") in ("Lookup", "MasterDetail") and d.get("referenceTo") and not d.get("targetExcluded"):
                    n = short_name(d["referenceTo"], ns_of(d["referenceTo"], ns))
                    parents[n] = parents.get(n, False) or d["type"] == "MasterDetail"
            names = sorted(parents, key=sortkey)
            items = [n + ("*" if parents[n] else "") for n in names[:6]]
            ptxt = ", ".join(items) + (", \u2026" if len(names) > 6 else "")
            purpose = trunc(o["description"], 90) if o["description"] else ""
            L.append("| %s | %s | %s | %s |" % (a, esc(o["label"]), esc(purpose), esc(ptxt)))
        L.append("")
    return "\n".join(L)


def ns_of(api, default):
    return api.split("__", 1)[0] if api.count("__") == 2 else None


def write(path, text, written):
    path.parent.mkdir(parents=True, exist_ok=True)
    if not text.endswith("\n"):
        text += "\n"
    path.write_bytes(text.encode("utf-8"))
    written.append(path)


def collect_files(root, cfg):
    """All generated-output files currently under root (relative posix paths)."""
    files = set()
    for app, a in cfg["apps"].items():
        out = root / a["out"]
        if (out / "index.md").is_file():
            files.add((Path(a["out"]) / "index.md").as_posix())
        od = out / "objects"
        if od.is_dir():
            for f in od.glob("*.md"):
                files.add((Path(a["out"]) / "objects" / f.name).as_posix())
        if (root / a["catalog"]).is_file():
            files.add(a["catalog"])
        if (out / "schema.json").is_file():
            files.add((Path(a["out"]) / "schema.json").as_posix())
    return files


def generate(cfg, source_root, out_root, use_head, overrides):
    exclude = set(cfg.get("exclude", []))
    cfg_ns = cfg.get("namespace")
    gvs_global = {}
    scans = {}
    # scan 24Utils first so its value sets are available as fallback; order is deterministic
    tmpdir = tempfile.mkdtemp(prefix="schemagen-", dir=os.environ.get("TMPDIR"))
    try:
        for app in sorted(cfg["apps"], key=lambda a: (a != UTILS_APP, a)):
            scans[app] = scan_app(app, cfg["apps"][app], source_root, out_root, exclude, gvs_global,
                                  tmpdir, use_head, overrides)
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)
    ctx = Ctx(cfg_ns, scans)
    ctx.exclude = exclude
    built = {app: build_app(app, scans[app], ctx, gvs_global) for app in sorted(scans)}
    children = compute_children(built, scans, ctx)

    written = []
    counts = {}
    for app in sorted(scans):
        scan, objs = scans[app], built[app]
        out = out_root / cfg["apps"][app]["out"]
        ns = ctx.app_ns(app)
        objdir = out / "objects"
        if objdir.exists():
            shutil.rmtree(objdir)
        ns_note = None
        if app == UTILS_APP:
            if ns is None:
                ns_note = "NAMESPACE UNKNOWN for 24Utils: names are emitted unprefixed"
            else:
                ns_note = "24Utils is a separate package; namespace `%s` read from its sfdx-project.json" % ns
        for api in sorted(objs, key=sortkey):
            write(objdir / (api + ".md"), render_object(app, api, objs[api], children), written)
        write(out_root / cfg["apps"][app]["catalog"], render_catalog(app, ns, objs, scan["repos"], exclude), written)
        write(out / "index.md", render_index(app, ns, objs, scan["repos"], ns_note), written)
        sj = {"app": app, "namespace": ns, "generatedFrom": scan["repos"], "objects": {}}
        if ns is None:
            sj["namespaceUnknown"] = True
        for api, o in objs.items():
            fields = {}
            for fapi, d in o["fields"].items():
                fields[fapi] = {k: v for k, v in d.items() if k != "details"}
            sj["objects"][api] = {"label": o["label"], "kind": o["kind"], "fields": fields,
                                  "children": children.get(api, [])}
            if o["description"]:
                sj["objects"][api]["description"] = trunc(o["description"], 400)
        write(out / "schema.json",
              json.dumps(sj, sort_keys=True, indent=1, ensure_ascii=False), written)
        counts[app] = len(objs)
    return written, counts


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--config", default=None)
    ap.add_argument("--source", default=None, help="override sourceRoot from config")
    ap.add_argument("--use-head", action="store_true",
                    help="read HEAD of every repo (git archive), ignoring config refs")
    ap.add_argument("--ref", action="append", default=[], metavar="REPO=REF",
                    help="override the ref for one repo (repeatable)")
    ap.add_argument("--check", action="store_true",
                    help="compare generated output with committed files; exit 1 on drift; writes nothing")
    args = ap.parse_args()
    here = Path(__file__).resolve().parent
    cfg_path = Path(args.config).resolve() if args.config else here / "schema-config.json"
    cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    repo_root = cfg_path.parent.parent  # <repo>/tools/schema-config.json -> <repo>
    source = args.source or cfg.get("sourceRoot") or ""
    if not source:
        sys.exit("ERROR: no sourceRoot in schema-config.json; pass --source <checkout with the Salesforce packages>")
    source_root = Path(source).resolve()
    overrides = {}
    for r in args.ref:
        if "=" not in r:
            sys.exit("ERROR: --ref expects <repo>=<ref>, got '%s'" % r)
        k, v = r.split("=", 1)
        overrides[k.strip().rstrip("/")] = v.strip()

    if args.check:
        tmp_out = Path(tempfile.mkdtemp(prefix="schemagen-check-", dir=os.environ.get("TMPDIR")))
        try:
            written, counts = generate(cfg, source_root, tmp_out, args.use_head, overrides)
            new = collect_files(tmp_out, cfg)
            old = collect_files(repo_root, cfg)
            diffs = []
            for f in sorted(new | old):
                if f not in old:
                    diffs.append("missing (not committed): " + f)
                elif f not in new:
                    diffs.append("stale (no longer generated): " + f)
                elif (tmp_out / f).read_bytes() != (repo_root / f).read_bytes():
                    diffs.append("differs: " + f)
        finally:
            shutil.rmtree(tmp_out, ignore_errors=True)
        if diffs:
            print("DRIFT: %d file(s) differ from generated output" % len(diffs))
            for d in diffs:
                print("  " + d)
            return 1
        print("OK: generated output identical to committed files (%d files)" % len(new))
        return 0

    written, counts = generate(cfg, source_root, repo_root, args.use_head, overrides)
    hashes = [hashlib.sha256(p.read_bytes()).hexdigest() + "  " + str(p.relative_to(repo_root))
              for p in sorted(written)]
    total_hash = hashlib.sha256("\n".join(hashes).encode()).hexdigest()
    print("objects per app: " + json.dumps(counts, sort_keys=True))
    print("files written: %d" % len(written))
    print("warnings: %d" % len(WARNINGS))
    print("output sha256: %s" % total_hash)
    return 0


if __name__ == "__main__":
    sys.exit(main())

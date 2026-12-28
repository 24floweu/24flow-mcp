#!/usr/bin/env python3
"""Ask the plugin the questions in cases.py against a scratch org and check the answers.

  python3 evals/live/run_live.py                     all cases, org mcpTest
  python3 evals/live/run_live.py late-orders scrap   only these cases
  python3 evals/live/run_live.py --plugin <dir>      another copy of the plugin (to compare versions)

Uses the local Salesforce DX MCP server with your `sf` login, so no hosted MCP calls. Only the query tool
is allowed: nothing is written to the org. Each case is one Claude session and counts towards your usage.
A regex PASS is a quick signal; read the saved answers in --out before relying on it.
"""
import argparse, json, pathlib, re, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor, as_completed
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from cases import CASES
ROOT = pathlib.Path(__file__).resolve().parents[2]
ap = argparse.ArgumentParser()
ap.add_argument("ids", nargs="*"); ap.add_argument("--org", default="mcpTest")
ap.add_argument("--plugin", default=str(ROOT / "plugins/24flow")); ap.add_argument("--out")
ap.add_argument("--workers", type=int, default=4); ap.add_argument("--timeout", type=int, default=150)
a = ap.parse_args()
if "fdo" in a.org.lower(): sys.exit("Refusing to run against the FDO: use a scratch org.")
unknown = set(a.ids) - {c["id"] for c in CASES}
if unknown: sys.exit(f"Unknown case(s): {', '.join(sorted(unknown))}")
out = pathlib.Path(a.out or tempfile.mkdtemp(prefix="24flow-live-")).resolve(); out.mkdir(parents=True, exist_ok=True)
work = out / "work"; work.mkdir(exist_ok=True)
plugin = str(pathlib.Path(a.plugin).resolve())
mcp = json.dumps({"mcpServers": {"salesforce-dx": {"command": "npx", "args": ["-y", "@salesforce/mcp", "--orgs", a.org, "--toolsets", "data"]}}})
TOOLS = "Read,Glob,Grep,Skill,mcp__salesforce-dx__run_soql_query,mcp__salesforce-dx__get_username"

def run(c):
    t = time.time()
    cmd = ["claude", "-p", c["prompt"], "--plugin-dir", plugin, "--setting-sources", "", "--strict-mcp-config", "--mcp-config", mcp,
           "--allowedTools", TOOLS, "--disallowedTools", "Bash,Write,Edit", "--add-dir", plugin, "--output-format", "stream-json", "--verbose"]
    answer, error, soql, skills = "", False, [], []
    try: text = subprocess.run(cmd, cwd=work, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=a.timeout).stdout
    except subprocess.TimeoutExpired: text = ""
    for line in text.splitlines():
        try: d = json.loads(line)
        except ValueError: continue
        if d.get("type") == "assistant":
            for b in d["message"]["content"]:
                if b.get("type") != "tool_use": continue
                if b["name"] == "Skill": skills.append(b["input"].get("skill"))
                if "soql" in b["name"]: soql.append(" ".join(str(b["input"].get("query")).split()))
        if d.get("type") == "result": answer, error = d.get("result") or "", bool(d.get("is_error"))
    bad = [f"missing /{r}/" for r in c["must"] if not re.search(r, answer, re.I)] + [f"unwanted /{r}/" for r in c["must_not"] if re.search(r, answer, re.I)]
    if error or not answer: bad = [f"NOT RUN: {answer[:80] or 'timeout or error'}"]  # for example the Claude session limit
    (out / f"{c['id']}.md").write_text(f"# {c['id']}\n\nQ: {c['prompt']}\nExpected: {c['expect']}\nSkills: {skills}\nCheck: {bad or 'PASS'}\n\n## SOQL\n" + "\n".join(f"- {q}" for q in soql) + f"\n\n## Answer\n{answer}\n")
    return c, bad, len(soql), time.time() - t

todo = [c for c in CASES if not a.ids or c["id"] in a.ids]; failed = 0
with ThreadPoolExecutor(a.workers) as ex:
    for f in as_completed([ex.submit(run, c) for c in todo]):
        c, bad, n, s = f.result(); failed += bool(bad)
        print(f"{'FAIL' if bad else 'PASS'} {c['id']:<20} {n:>2} queries {s:>4.0f}s {'; '.join(bad)}{' (date-dependent)' if bad and c['relative'] else ''}", flush=True)
print(f"{len(todo) - failed}/{len(todo)} passed. Answers: {out}")
sys.exit(bool(failed))

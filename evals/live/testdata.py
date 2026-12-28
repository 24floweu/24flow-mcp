#!/usr/bin/env python3
"""Create or remove the edge-case records for the live tests in a scratch org.

  python3 evals/live/testdata.py create     removes older copies first, then creates them around next week
  python3 evals/live/testdata.py delete

Everything hangs on teams, one employee and one planner view whose names start with "MCP Edge".
"""
import json, subprocess, sys
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo
ORG = "mcpTest"; TZ = ZoneInfo("Europe/Brussels"); P = "sfy24__"
LINE, WEEKEND, NOEND, DUR = "MCP Edge Line", "MCP Edge Weekend", "MCP Edge Openend", "MCP Edge Duration"

def sf(*a):
    r = subprocess.run(["sf", *a, "-o", ORG, "--json"], capture_output=True, text=True)
    d = json.loads(r.stdout or "{}")
    if d.get("status") != 0: sys.exit(f"sf {' '.join(a)}\n{d.get('message') or r.stderr}")
    return d["result"]
def ids(q): return [x["Id"] for x in sf("data", "query", "-q", q)["records"]]
def new(obj, **f):
    v = " ".join(f"{k if k in ('Name',) else P + k}='{x}'" for k, x in f.items())
    return sf("data", "create", "record", "-s", P + obj, "-v", v)["id"]
def at(d, h): return datetime(d.year, d.month, d.day, h, tzinfo=TZ).astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def delete():
    n = 0
    for obj, w in [("Time_Entry__c", f"{P}Employee__r.Name = 'MCP Edge Person'"), ("Operation__c", f"{P}Team__r.Name LIKE 'MCP Edge%'"),
                   ("EmployeeTeam__c", f"{P}Team__r.Name LIKE 'MCP Edge%'"), ("DataSetDataSource__c", f"{P}DataSource__r.Name LIKE 'MCP Edge%'"),
                   ("DataSet__c", "Name LIKE 'MCP Edge%'"), ("DataSource__c", "Name LIKE 'MCP Edge%'"),
                   ("Employee__c", "Name = 'MCP Edge Person'"), ("Team__c", "Name LIKE 'MCP Edge%'")]:
        for i in ids(f"SELECT Id FROM {P}{obj} WHERE {w}"): sf("data", "delete", "record", "-s", P + obj, "-i", i); n += 1
    print("deleted", n)

def create():
    today = datetime.now(TZ).date(); mon = today + timedelta(days=7 - today.weekday()); d = lambda n: mon + timedelta(days=n)
    team = {n: new("Team__c", Name=n, Category__c="Cell") for n in (LINE, WEEKEND, NOEND, DUR)}
    def op(t, subject, start, stop=None, minutes=None):
        f = dict(Subject__c=subject, Team__c=team[t], Status__c="New", Start_Date__c=start)
        if stop: f["End_Date__c"] = stop
        if minutes: f["ThroughputTimeMinutes__c"] = minutes
        new("Operation__c", **f)
    for i in range(5): op(LINE, f"Edge step {i + 1}", at(d(i), 8), at(d(i), 16))
    op(LINE, "Edge running", at(d(-3), 8), at(d(0), 12))            # starts Friday before, runs into Monday
    op(WEEKEND, "Edge saturday", at(d(5), 8), at(d(5), 12)); op(WEEKEND, "Edge sunday", at(d(6), 8), at(d(6), 12))
    op(NOEND, "Edge complete", at(d(1), 8), at(d(1), 16)); op(NOEND, "Edge no end", at(d(2), 8))
    for i in range(5): op(DUR, f"Edge duration {i + 1}", at(d(i), 8), minutes=480)
    op(DUR, "Edge duration running", at(d(-3), 8), minutes=5760)    # Friday 08:00 + 4 days = Tuesday 08:00
    src = new("DataSource__c", Name="MCP Edge Duration Operations", ObjectToSelect__c=P + "Operation__c", StartReference__c=P + "Start_Date__c",
              DurationReference__c=P + "ThroughputTimeMinutes__c", Event_Scheduling_Type__c="DURATION", EventDisplayNameReference__c=P + "Subject__c",
              ResourceObjectName__c=P + "Team__c", ResourceDisplayNameReference__c="Name", Resource__c=P + "Team__c", UnplannedWorkType__c="TIME")
    ds = new("DataSet__c", Name="MCP Edge Duration Planning", View_Preset__c="X24Planner_week")
    new("DataSetDataSource__c", Planning_Dataset__c=ds, DataSource__c=src)
    person = new("Employee__c", Name="MCP Edge Person"); new("EmployeeTeam__c", Employee__c=person, Team__c=team[LINE])
    act = ids(f"SELECT Id FROM {P}Time_Activity__c WHERE Name = 'MCP Production' LIMIT 1")[0]
    for day, h in ((d(-12), 8), (d(-8), 4)):                        # Wednesday 8 h and Sunday 4 h of last week
        new("Time_Entry__c", Employee__c=person, Time_Activity__c=act, Start__c=at(day, 8), Stop__c=at(day, 8 + h))
    print("created around the week of", mon)

if __name__ == "__main__":
    if sys.argv[1:] not in (["create"], ["delete"]): sys.exit(__doc__)
    delete()
    if sys.argv[1] == "create": create()

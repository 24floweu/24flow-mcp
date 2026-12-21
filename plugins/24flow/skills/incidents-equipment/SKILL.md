---
name: incidents-equipment
description: Answers 24Factory questions about machines and incidents - machines with an ANDON problem (red, orange, blue), open incidents for the plant or a team, escalated incidents, incidents per month, per machine, per team or per status, and recurring problems on the same machine. Use for "which machines are down", "open incidents", "incidents on team Welding", "which incidents are escalated", "which machine has the most incidents", "are there recurring issues", "incidents in the last two weeks".
---

# Incidents and equipment

Machine status (ANDON) and incidents in 24Factory. OEE per machine is a KPI in `reports`; incidents in a team status or shift handover are collected by `team-status`.

## Before you answer

Read and follow the [shared rules](../../shared/README.md). Data model: [24factory](../../shared/products/24factory/overview.md); Incident and Equipment fields in [24factory fields](../../shared/products/24factory/fields.md).

Recipes with SOQL, presentation and notes: [reference/recipes.md](reference/recipes.md). Pick the closest recipe, fill in the inputs, run it. The first line `-- fields: <objects>` in each SQL block is a maintainer comment: drop it before running.

## Rules

1. **Team of an incident.** Use `FromTeam__c` / `ToTeam__c` where the version has them, and the team's machines (`sfy24__TeamEquipment__c`). The operation's team alone misses most incidents, because they are raised on a machine. A semi-join cannot be inside `OR`: run two queries and merge.
2. **Status values.** `New`, `Ongoing`, `Escalated`, `Finished`. Open = not `Finished`.
3. **ANDON values.** `Green` running, `Orange` warning, `Red` halted, `White` completed, `Blue` quality problem. "Problems" = `Red`, `Orange`, `Blue`.
4. **Period** of an incident is its `CreatedDate`. Default the last 14 days for lists and the last 90 days for counts per machine; state it.
5. **Recurring** means the same machine and subject more than once. Subjects are free text: when the grouped query finds nothing, look at the incidents of the machine with the most incidents before concluding there is no pattern.
6. **Closing or escalating** an incident is a change: show the incident and its status ([read-only.md](../../shared/read-only.md)).

## Picking a recipe

| Question | Recipe |
|---|---|
| machines down, ANDON red/orange/blue | 1 |
| open incidents, escalated, incidents of team X | 2 |
| incidents per month, trend | 3 |
| most incidents per machine, team or status; recurring problems | 4 |

## Answer format

- Headline: count and scope, "5 open incidents for Welding (2 escalated), oldest 12 days".
- Table: Incident, Subject, Status, Machine, From → To team, PO, Opened (days ago). Newest first; escalated on top when asked about urgency.
- One insight line when evident: the machine with most incidents, an incident open for long.

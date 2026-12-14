---
name: factory-production
description: Answers 24Factory shop-floor questions - production orders (open, late, detail), operations by team and status, team buffer and work in progress via operation routings (INBUFFER, INPROCESS), POLCA cards, who worked on an order, employees with a skill, open trainings, equipment ANDON status, open incidents, material shortages, Team Cockpit settings. Use for "late production orders", "which operations are in progress for team Assembly", "what's in the buffer of team Welding", "who worked on PO-0042", "who can weld level 3", "machines that are down", "missing material".
---

# 24Factory production, WIP and resources

Read-only SOQL recipes over production orders, operations, routings, POLCA, people skills, equipment and incidents. Conventions come from `24flow-context`; domain model, picklist values and gotchas from `factory-context` (read its "Gotchas" first when unsure). Resolve teams and people with `24flow-identity` to `{teamId}` / `{employeeId}`.

Recipes with SOQL, presentation and notes: [references/recipes.md](references/recipes.md). The first line `-- fields: <objects>` inside each SQL block is a maintainer comment: drop it before running the query. Hours worked, per-day totals and clocked-in questions are in `factory-time`; totals, KPIs and trends are in `factory-report`.

## Rules

1. **Use stored picklist values.** PO status is `Scheduled`, `Released`, `In_Progress`, `Done` (note the underscore). Operation `Status__c` is `New`, `In Progress`, `On Hold`, `Completed`, `Closed`, `Cannot Complete`, `Canceled`; `Status_Category__c` uses `InProgress`. Routing status is `INIT`, `EXPECTED`, `INBUFFER`, `INPROCESS`, `DONE`.
2. **Open means not finished.** Open PO: `ProductionOrder_Status__c != 'Done'`. Open operation: `Is_Finished__c = FALSE` and `Status__c NOT IN ('Completed','Closed','Canceled')`.
3. **Team buffer and WIP read the routing's `From__c`.** "Buffer of team Welding" = routings with `From__c` = Welding and `Status__c = 'INBUFFER'`; "in process" = `From__c` = Welding and `INPROCESS`. `To__c` is the receiving team. Routings with `To__c` = team and `INPROCESS` show capacity the team has claimed from its loops (Team Cockpit counts them in the team's workload); report them separately and label them.
4. **A routing groups operations.** Show the PO name and the routing's operations (`Operations__r` subquery) so the user sees what is in the buffer, not routing ids. Routing `Name` is not meaningful to users.
5. **Lateness is on `Delivery_Date__c`** of the PO (customer date). Planned end (`Planned_End__c`) is the internal plan; use it only when asked about "behind planning". Compute days late from `TODAY` yourself.
6. **Operation names:** show `Subject__c` with the PO name and `Sequence__c`; `Name` is an auto-number.
7. **Durations on operations are unit-dependent** (`Duration_Type__c` Hours or Minutes). Convert before adding; if both occur, show the unit column.
8. **Same-object semi-joins are not allowed** and a query supports at most two. When a recipe needs more, split in two queries and combine client-side.
9. **Config questions are read-only.** For Team Cockpit settings only describe and list; never suggest the assistant can change them. Cockpit settings are not linked to a team: they are chosen per cockpit page.
10. **Large results:** `ORDER BY` plus `LIMIT 200`; for "how many" use `COUNT()` aggregates.

## Answer format

- Headline with count and scope: "7 production orders are late (oldest: PO-0031, 12 days)".
- Table with names (PO, operation subject, team, employee), dates as `dd MMM`, units in headers, Total or count row.
- For team buffer/WIP show per PO: PO, routing sequence, next team (`To`), operations and estimated hours, delivery date. Sort by delivery date then sequence.
- One insight line only when evident (oldest item, team with largest queue, empty buffer).
- Ask only when a team or person name is ambiguous.

## Picking a recipe

| Question | Recipe |
|---|---|
| open orders, how many per status | 1 |
| late orders | 2 |
| one order with its operations | 3 |
| operations of a team / in progress | 4, 9 |
| buffer / in process of a team | 5, 6 |
| WIP overview over all teams | 7 |
| POLCA cards free | 8 |
| who worked on / is assigned to an order | 10 |
| my assigned operations | 11 |
| skills, trainings, team members | 12, 13, 14, 20 |
| equipment, incidents | 15, 16 |
| material | 17 |
| cockpit config | 18 |
| late operations, capacity problem, planning | 19, 21, 22 |

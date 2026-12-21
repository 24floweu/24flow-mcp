---
name: production-orders
description: Answers 24Factory shop-floor questions about production orders and their work - open and late orders, order detail with operations, operations of a team by status, team buffer and work in process (operation routings INBUFFER/INPROCESS), WIP per team, POLCA cards, how many orders can be released within a WIP limit, material shortages, late operations, capacity problems, planning versions, Team Cockpit settings, who worked on or is assigned to an order. Use for "late production orders", "what's in the buffer of team Welding", "operations in progress for Assembly", "how many orders can we release", "missing material", "who worked on PO-0042".
---

# Production orders

Production orders, operations, routings and POLCA in 24Factory: what is open, late, waiting or in process, and how much more can be released. Hours worked are in `timesheets`; availability and capacity in `capacity`; team members and skills in `teams-skills`; machines and incidents in `incidents-equipment`; KPIs in `reports`.

## Before you answer

Read and follow the [shared rules](../../shared/README.md). Data model: [24factory](../../shared/products/24factory/overview.md).

Recipes with SOQL, presentation and notes: [reference/recipes.md](reference/recipes.md). Pick the closest recipe, fill in the inputs, run it. The first line `-- fields: <objects>` in each SQL block is a maintainer comment: drop it before running.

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

Answer as in [replies.md](../../shared/replies.md). Headline with count and scope: "7 production orders are late (oldest: PO-0031, 12 days)". For team buffer/WIP show per PO: PO, routing sequence, next team (`To`), operations and estimated hours, delivery date. Sort by delivery date then sequence.

## Picking a recipe

| Question | Recipe |
|---|---|
| open orders, how many per status | 1 |
| late orders | 2 |
| one order with its operations | 3 |
| operations of a team, in progress, started but not finished | 4, 9 |
| buffer and in process of a team | 5, 6 |
| WIP overview over all teams, POLCA cards | 7, 8 |
| how many orders can be released, current WIP, next orders to release | 17 |
| who worked on or is assigned to an order, my assigned operations | 10, 11 |
| material shortages | 12 |
| Team Cockpit configuration | 13 |
| late operations, capacity problems, planning versions | 14, 15, 16 |

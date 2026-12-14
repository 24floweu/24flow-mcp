---
name: factory-context
description: Domain model and status reference for 24Factory (24Flow manufacturing app, namespace sfy24) - production orders, operations, teams, operation routings (INIT/EXPECTED/INBUFFER/INPROCESS/DONE), POLCA, employees, time entries, skills, equipment, incidents. Use when a user asks anything about shop-floor data - "late production orders", "what's in the buffer of team Welding", "my time registrations", "who worked on PO-0042", "operations in progress" - to learn which objects, fields and exact picklist values to use and which factory skill answers the question.
---

# 24Factory domain model

Read-only guidance for answering manufacturing questions through the Salesforce MCP connector (`sobject-reads`, runs as the signed-in user). Follow `24flow-context` for general conventions (namespaced API names, date literals, default period, LIMIT/ORDER BY, names not Ids, tables with totals, when to ask). Resolve people and teams with `24flow-identity`.

All API names carry the `sfy24__` prefix, e.g. `sfy24__Operation__c`, `sfy24__Status__c`. "Timesheets" and "time registrations" are `sfy24__Time_Entry__c`.

## Which skill answers what

| Question about | Skill |
|---|---|
| Time registrations, hours, clocked-in now, missing registrations, time off | `factory-time` |
| Production orders, operations, team buffer/WIP, POLCA, skills, trainings, equipment, incidents, material shortages, cockpit settings | `factory-production` |
| Totals over time, utilisation, throughput, lead time, on-time rate, scrap, OEE, activity mix | `factory-report` |
| "me", "Jan Peeters", "team Assembly" to Ids | `24flow-identity` |

Key fields per object (type, meaning, exact values): [references/key-objects.md](references/key-objects.md). Relationship map: [references/domain-model.md](references/domain-model.md). Every status picklist: [references/status-reference.md](references/status-reference.md). For any field not listed, describe the object in the org with the connector's schema tool (e.g. `getObjectSchema`) before querying.

## Entities in one screen

- **Production Order** `sfy24__ProductionOrder__c`: the job to produce `Quantity__c` of `Product__c` for `Account__c` by `Delivery_Date__c`. Can have a parent (`Parent_ProductionOrder__c`, sub-orders) and a predecessor. Status in `ProductionOrder_Status__c`.
- **Operation** `sfy24__Operation__c`: one work step of a PO (`Production_Order__c`), done by a **Team** (`Team__c`). Name is an auto-number, so show `Subject__c`. Has `Estimated_Duration__c`, `Quantity_Required__c` (formula from PO), `Quantity_Completed__c`, `Percentage_completion__c`.
- **Team** `sfy24__Team__c`: `Category__c` Cell / Cluster / Resource; hierarchy via `Parent_Team__c`; lead in `Team_Lead__c` (Employee).
- **Operation Routing** `sfy24__Operation_Routing__c`: a hand-over of a package of operations from team `From__c` to team `To__c` within one PO. Its `Status__c` drives the shop-floor board: INIT, EXPECTED, INBUFFER, INPROCESS, DONE. Operations point to their routing through `Operation__c.Operation_Routing__c`.
- **POLCA Paired Cell** `sfy24__POLCA_Paired_Cell__c`: a card/time loop between `From__c` and `To__c` team. Limits work in progress: `NumberCards__c`, `Claimed_Cards__c`, `AvailableCards__c`, `Status__c` Free/Used.
- **Employee** `sfy24__Employee__c`: `Firstname__c`, `Lastname__c`, `User__c` (Salesforce User), `Manager__c`, `CapacityRenewableDaily__c` (minutes/day), `CanStartParallelTimeEntries__c`. Teams through `sfy24__EmployeeTeam__c` (many-to-many).
- **Time Entry** `sfy24__Time_Entry__c`: one clock-in/clock-out of an employee on an operation with an activity (`Time_Activity__c`).
- **Operation Employee** `sfy24__Operation_Employee__c`: planned/assigned employee on an operation (not actual time).
- **Skills and training**: `Employee_Skill__c` (skill catalogue), `Employee_Skill_Assignment__c` (employee has skill at level), `TeamSkill__c` (team requires skill at a level), `Training__c`, `Employee_Training__c`.
- **Equipment** `sfy24__Equipment__c` with `ANDON_Status__c`; assigned to operations via `Equipment_Assignment__c`; `OEE__c` hangs under the assignment.
- **Incident** `sfy24__Incident__c` on equipment, operation or PO.
- **Material** `sfy24__Operation_Product__c`: product needed by an operation, with `Status__c` and `Stock_ok__c`.
- **Scrap/output**: `sfy24__OperationScrap__c` (quantity + `Reason__c`), `sfy24__Operation_Output_Trace__c` (Type Output/Scrap/Rework, created on time-entry stop when quantity > 0).
- **Team Cockpit configuration**: `sfy24__TeamviewerSetting__c` plus Item/Action/Flow/HighlightRule children. Not linked to a team; one setting is chosen per cockpit page.
- Others (rarely asked): planning optimizer (`PlanningVersion__c`, `PlanningAllocation*`), MCT maps, batches, serial numbers, WMS (`Wms*`), classification, Order Pool settings. Describe them in the org with the connector's schema tool when asked.

## Gotchas that cause wrong answers

1. **Operation status has two fields with different spelling.** `Status__c` values: `New`, `In Progress` (space), `On Hold`, `Completed`, `Closed`, `Cannot Complete`, `Canceled`. `Status_Category__c` values: `New`, `InProgress` (no space), `OnHold`, `Completed`, `Closed`, `None`, `CannotComplete`, `Canceled`. Filter on one field consistently; prefer `Status__c` and also check `Is_Finished__c`.
2. **PO status API value differs from label.** Store `In_Progress`, show "In Progress". Values: `Scheduled`, `Released`, `In_Progress`, `Done`. SOQL needs `'In_Progress'`.
3. **Routing status is upper-case without spaces**: `INIT`, `EXPECTED`, `INBUFFER`, `INPROCESS`, `DONE`.
4. **Team buffer uses `From__c`.** The team that does the work is `From__c`; `To__c` is the next team that claims the hand-over. A team's buffer is routings with `From__c` = team and `INBUFFER`; its in-process work is `From__c` = team and `INPROCESS`. Routings with `To__c` = team and `INPROCESS` are cards the team has claimed from its own loop (capacity used), not its own work.
5. **Running time entry = `Stop__c = NULL`.** `DurationMinutes__c` and `Duration_Hours__c` are formulas `(Stop - Start)` with blanks treated as zero: on a running entry they return a huge negative number. Always add `Stop__c != NULL` before summing durations.
6. **Time Entry has no team field and no date field.** Team = `Operation__r.Team__c` (or the employee's `EmployeeTeam__c` rows). Period filters use `Start__c`.
7. **Time Entry parent fields can be empty.** `Operation__c` may be null (activity without an operation, e.g. cleaning) and `ProductionOrder__c` is not always filled. To reach the PO use `Operation__r.Production_Order__r` as fallback.
8. **Names.** Employee display name is `Name` (also `Firstname__c`, `Lastname__c`). Operation `Name` is an auto-number like 0042: show `Subject__c` and the PO `Name`. Operation Routing `Name` is text; `TeamviewerName__c` concatenates PO and team names.
9. **Employee has no Team field** in the schema. Team membership is always `EmployeeTeam__c`.
10. **`Time_Off__c.Status__c` and `Type__c` are free text**, not picklists. Absence also appears in `EmployeePlanning__c` (`Type__c` DEFAULT/VACATION/SICKNESS/OTHER) and public holidays in `Company_Time_Off__c`.
11. **Operation has no completion timestamp.** For "when was it finished" use the last time-entry `Stop__c` (see `factory-report`).
12. **Duration units.** `Operation__c.Estimated_Duration__c` and `Duration__c` are in `Duration_Type__c` (Hours or Minutes). Convert before adding. Time entries are always in minutes (`DurationMinutes__c`) or hours (`Duration_Hours__c`).

## Answering pattern

1. Identify the entity and which skill covers it.
2. Resolve person/team with `24flow-identity` if the question names one.
3. Run the matching recipe from that skill; adapt filters, never the field names.
4. Present a table with units and totals, state the period used, then one line of insight.

# 24Factory data model

> Version: 24Flow core 5.27.0, 24Utils 2.8.0

Production orders, operations, teams, people, time, equipment and incidents of 24Factory. Follow the [shared rules](../../README.md). People and teams are resolved with [identity.md](../../identity.md).

All API names carry the `sfy24__` prefix, e.g. `sfy24__Operation__c`, `sfy24__Status__c`. "Timesheets", "hours" and "time registrations" are `sfy24__Time_Entry__c`. A team, cell, cluster, resource or work center is `sfy24__Team__c`. A production order is also called a work order, job or project.

## Entities in one screen

- **Production Order** `sfy24__ProductionOrder__c`: the job to produce `Quantity__c` of `Product__c` for `Account__c` by `Delivery_Date__c`. Can have a parent (`Parent_ProductionOrder__c`, sub-orders) and a predecessor. Status in `ProductionOrder_Status__c`.
- **Operation** `sfy24__Operation__c`: one work step (task) of a PO (`Production_Order__c`), done by a **Team** (`Team__c`). Name is an auto-number, so show `Subject__c`. Has `Estimated_Duration__c`, `Quantity_Required__c` (formula from PO), `Quantity_Completed__c`, `Percentage_completion__c`. Type of an operation: `sfy24__Operation_Type__c`; production type of a PO: `sfy24__ProductionOrderType__c`. Predecessor / dependency: `sfy24__Predecessor__c`, `sfy24__OperationDependency__c`.
- **Team** `sfy24__Team__c`: `Category__c` Cell / Cluster / Resource; hierarchy via `Parent_Team__c`; lead in `Team_Lead__c` (Employee).
- **Operation Routing** `sfy24__Operation_Routing__c`: a hand-over of a package of operations from team `From__c` to team `To__c` within one PO. Its `Status__c` drives the shop-floor board: INIT, EXPECTED, INBUFFER, INPROCESS, DONE. Operations point to their routing through `Operation__c.Operation_Routing__c`.
- **POLCA Paired Cell** `sfy24__POLCA_Paired_Cell__c`: a card/time loop between `From__c` and `To__c` team. Limits work in progress: `NumberCards__c`, `Claimed_Cards__c`, `AvailableCards__c`, `Status__c` Free/Used.
- **Employee** `sfy24__Employee__c`: `Firstname__c`, `Lastname__c`, `User__c` (Salesforce User), `Manager__c`, `CapacityRenewableDaily__c` (minutes/day), `CanStartParallelTimeEntries__c`. Teams through `sfy24__EmployeeTeam__c` (many-to-many).
- **Time Entry** `sfy24__Time_Entry__c`: one clock-in/clock-out of an employee on an operation with an activity (`Time_Activity__c`; presets `sfy24__TimeActivityPreset__c`).
- **Operation Employee** `sfy24__Operation_Employee__c`: planned/assigned employee on an operation (not actual time).
- **Skills and training**: `Employee_Skill__c` (skill catalogue), `Employee_Skill_Assignment__c` (employee has skill at level), `TeamSkill__c` (team requires skill at a level), `Training__c`, `Employee_Training__c`.
- **Equipment** `sfy24__Equipment__c` with `ANDON_Status__c`; assigned to operations via `Equipment_Assignment__c`; `OEE__c` hangs under the assignment.
- **Employee Planning** `sfy24__EmployeePlanning__c` and **team capacity** `sfy24__SchedMtoTeamCapacity__c` come from the Schedule4MTO package: planned shifts and absences per employee, available versus required minutes per team per day. Fields and pitfalls: [schedule4mto](../schedule4mto/overview.md).
- **Incident** `sfy24__Incident__c` on equipment, operation or PO; newer versions also have `FromTeam__c`/`ToTeam__c`.
- **Material** `sfy24__Operation_Product__c`: product needed by an operation, with `Status__c` and `Stock_ok__c`.
- **Scrap/output**: `sfy24__OperationScrap__c` (quantity + `Reason__c`), `sfy24__Operation_Output_Trace__c` (Type Output/Scrap/Rework, created on time-entry stop when quantity > 0).
- **Team Cockpit configuration**: `sfy24__TeamviewerSetting__c` plus Item/Action/Flow/HighlightRule children. Not linked to a team; one setting is chosen per cockpit page.
- **Less-asked objects** (describe in the org before querying): planning optimizer (`sfy24__PlanningVersion__c`, `sfy24__PlanningAllocation*__c`); MCT (`sfy24__MctMap__c`, `sfy24__MctMapSequence__c`, `sfy24__MctMapStep__c`); batch/lot `sfy24__Batch__c`; serial numbers `sfy24__SerialNumber__c` and assignment `sfy24__SerialNumberAssignment__c`; warehouse `sfy24__Warehouse__c`, `sfy24__StorageLocation__c`, `sfy24__WmsZone__c`, `sfy24__WmsLocation__c`, `sfy24__WmsProductStock__c`, `sfy24__WmsProductMovement__c`, `sfy24__WmsHandlingUnit__c`, `sfy24__LogisticUnit__c`; classification `sfy24__ClassificationClass__c`, `sfy24__ClassificationCharacteristic__c`; order pool `sfy24__Order_Pool_Setting__c` (UI configuration; the orders themselves are ProductionOrder/Operation). Product and customer are standard `Product2` and `Account` with `sfy24__` fields.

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
10. **Absences have up to three sources.** `Time_Off__c` (free-text `Status__c`/`Type__c`; not in every version), `EmployeePlanning__c` (`Type__c` VACATION/SICKNESS/OTHER) and company-wide days in `Company_Time_Off__c`. Show absences with dates only, never the type ([absences.md](../../absences.md)). Check which exist and have data. Try `Time_Off__c` once per conversation; after `INVALID_TYPE` do not query it again.
11. **Operation has no completion timestamp.** For "when was it finished" use the last time-entry `Stop__c` (see `reports`).
12. **Duration units.** `Operation__c.Estimated_Duration__c` and `Duration__c` are in `Duration_Type__c` (Hours or Minutes). Convert before adding. Time entries are always in minutes (`DurationMinutes__c`) or hours (`Duration_Hours__c`).
13. **Employee Planning periods use `PlannedStart__c`/`PlannedEnd__c`.** `EmployeePlanning__c.Date__c` is usually empty; a filter on it returns nothing.
14. **Expected hours** (what someone should have worked) follow one order: Employee Planning, then work schedule, then daily capacity. See [expected-hours.md](../../expected-hours.md). `CapacityRenewableDaily__c` is often empty, so never use it alone.
15. **Incident team** is not only the operation's team: use `FromTeam__c`, then the equipment's team, then the operation's team (see [fields.md](fields.md)).

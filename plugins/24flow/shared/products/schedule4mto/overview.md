# Schedule4MTO

> Version: 24Flow | Scheduling for MTO Manufacturers 3.55.0

Schedule4MTO (Scheduling for MTO) is the 24Flow package that plans people, teams and machines for make-to-order production. It adds planning and capacity objects on top of 24Factory and work schedule fields on the employee. Follow the [shared rules](../../README.md). People and teams are resolved with [identity.md](../../identity.md).

All API names carry the `sfy24__` prefix. The package is not installed in every org: if its objects do not exist, say so ([org-capability.md](../../org-capability.md)).

## Entities in one screen

- **Employee Planning** `sfy24__EmployeePlanning__c`: planned shifts (`Type__c` `DEFAULT`, `MainType__c` `Available`) and absences (`VACATION`, `SICKNESS`, `OTHER`, `MainType__c` `Unavailable`) per employee, with `PlannedStart__c` / `PlannedEnd__c`. Linked to the membership (`EmployeeTeam__c`), so the team is `EmployeeTeam__r.Team__c`. Show absences with dates only, never the type ([absences.md](../../absences.md)).
- **Work schedule** on `sfy24__Employee__c`: minutes per weekday in `Workschedule<Day>Min__c` (Monday to Sunday).
- **Team capacity** `sfy24__SchedMtoTeamCapacity__c`: per team per day (or week) the original capacity, the available capacity after absences, the required capacity (planned work) and the load `Capacity__c` = required / available. Above 80 % is a warning, above 100 % is over capacity.
- **Machine capacity** `sfy24__SchedMtoEquipmentCapacity__c` and **equipment planning** `sfy24__EquipmentPlanning__c`: the same idea for machines.
- **Team planning** `sfy24__TeamPlanning__c`, **operation capacity** `sfy24__SchedMtoOperationCapa__c`, **planning allocation** `sfy24__PlanningAllocationOperation__c` and the **production matrix** `sfy24__SchedMtoProductionMatrix__c`: how planned work is spread over teams and days. Describe them in the org with the connector's schema tool before querying.

## Gotchas that cause wrong answers

1. **Planning periods are an overlap.** An absence can span several days. Filter `PlannedStart__c < {periodEnd} AND PlannedEnd__c > {periodStart}` with explicit UTC boundaries, never `Date__c` (usually empty), and never a date literal on both sides (it missed rows in testing).
2. **Not planned is not available.** No Employee Planning record means "not planned", not "available".
3. **Expected hours** come from planning, then the work schedule, then the employee's daily capacity: [expected-hours.md](../../expected-hours.md).
4. **Capacity rows may have an empty `Type__c`**: then they are daily rows.

Key fields: [fields.md](fields.md).

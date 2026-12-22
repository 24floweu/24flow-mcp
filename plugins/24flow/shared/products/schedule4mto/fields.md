# Schedule4MTO key objects and fields

All API names carry the `sfy24__` prefix.

## sfy24__EmployeePlanning__c (Employee Planning: planned shifts and absences)

| Field | Type | Meaning |
|---|---|---|
| `sfy24__Employee__c` → Employee (rel `sfy24__Employee__r`) | Lookup | who |
| `sfy24__EmployeeTeam__c` → Employee Team (rel `sfy24__EmployeeTeam__r`) | Lookup | membership the planning belongs to: `sfy24__EmployeeTeam__r.sfy24__Team__c` is the team |
| `sfy24__PlannedStart__c`, `sfy24__PlannedEnd__c` | DateTime | planned window. **Filter periods on these**, not on `Date__c` |
| `sfy24__Date__c` | Date | often empty; do not filter on it |
| `sfy24__Type__c` | Picklist | `DEFAULT` (planned work), `VACATION`, `SICKNESS`, `OTHER` |
| `sfy24__MainType__c` | Picklist | `Available` (DEFAULT) or `Unavailable` (absences). Added by Scheduling for MTO and defaults to `Available`, so an absence saved without it reads as `Available`: filter on `Type__c` instead ([absences.md](../../absences.md)) |
| `sfy24__DurationMinutes__c` | Number | planned minutes; for an absence over several days this is the total of the span |
| `sfy24__ActualStart__c`, `sfy24__ActualEnd__c`, `sfy24__Status__c` | DateTime / Text | optional actuals and status |
| `sfy24__Team_Equipment__c` → Team Equipment | Lookup | planned on a machine of the team (optional) |

A planning record belongs to the day of `PlannedStart__c` in the org time zone. Absences can span several days: overlap test `PlannedStart__c < {periodEnd} AND PlannedEnd__c > {periodStart}`.

## Expected hours of an employee

See [expected-hours.md](../../expected-hours.md): planning, then work schedule, then daily capacity.

## sfy24__SchedMtoTeamCapacity__c (team capacity, Schedule4MTO)

| Field | Type | Meaning |
|---|---|---|
| `sfy24__Team__c` → Team | Lookup | team |
| `sfy24__Date__c`, `sfy24__Date_End_Week__c` | Date / Formula | day (or week start and end) |
| `sfy24__Type__c` | Picklist | `Day`, `Week`; may be empty (then daily rows) |
| `sfy24__Original_Capacity__c`, `sfy24__Available_Capacity__c` | Number | capacity in minutes before and after absences |
| `sfy24__Required_Capacity__c` | Number | minutes of planned work |
| `sfy24__Capacity__c` | Percent formula | load = required / available |
| `sfy24__Required_Capacity_Simulation__c`, `sfy24__Capacity_Simulation__c` | Number / Percent | same for a simulation run |

Only present when the Scheduling for MTO package is installed. Load above 80 % is a warning, above 100 % is over capacity.


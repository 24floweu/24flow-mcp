# Expected hours of an employee

"How long should this person have worked on day X" is needed for timesheet checks, missing registrations, overtime, utilisation and availability. 24Flow orgs fill it in different places, so every skill uses the same order. Use the first source that has data for that employee and day, and say which one was used.

| # | Source | How | Notes |
|---|---|---|---|
| 1 | **Employee Planning** `sfy24__EmployeePlanning__c` | sum of `sfy24__DurationMinutes__c` of `DEFAULT` records whose `sfy24__PlannedStart__c` falls on that day (user's time zone) | the real plan per day; filter periods on `PlannedStart__c`/`PlannedEnd__c`, not on `Date__c` (usually empty) |
| 2 | **Work schedule** on the employee | `sfy24__Employee__c.sfy24__Workschedule<Weekday>Min__c` for that weekday (Monday … Sunday) | fields added by Scheduling for MTO; may not exist |
| 3 | **Daily capacity** | `sfy24__EmployeeTeam__c.sfy24__CapacityRenewableDaily__c`, else `sfy24__Employee__c.sfy24__CapacityRenewableDaily__c`, Monday to Friday | often empty |

Then apply the days off, which always make the expected time 0:

- **Absences:** `sfy24__EmployeePlanning__c` with `sfy24__Type__c IN ('VACATION','SICKNESS','OTHER')` in `WHERE` covering the day. Never select or show the type ([absences.md](absences.md)); do not filter on `sfy24__MainType__c`. An absence can span several days: it covers a day when `PlannedStart__c` is before the end of the day and `PlannedEnd__c` after its start. Also `sfy24__Time_Off__c` where it exists (free-text status; never select its type).
- **Company days off:** `sfy24__Company_Time_Off__c.sfy24__Date__c`.

If no source has data for an employee, say "no expected hours set" for that person. Never assume 8 hours.

## Queries

```sql
-- fields: sfy24__EmployeePlanning__c, sfy24__EmployeeTeam__c
-- planned shifts; for absences run it again with sfy24__Type__c IN ('VACATION','SICKNESS','OTHER') and without DurationMinutes__c
SELECT sfy24__Employee__c, sfy24__Employee__r.Name, sfy24__PlannedStart__c, sfy24__PlannedEnd__c, sfy24__DurationMinutes__c
FROM sfy24__EmployeePlanning__c
WHERE sfy24__Type__c = 'DEFAULT'
  AND sfy24__Employee__c IN (SELECT sfy24__Employee__c FROM sfy24__EmployeeTeam__c WHERE sfy24__Team__c = '{teamId}')
  AND sfy24__PlannedStart__c < {periodEnd} AND sfy24__PlannedEnd__c > {periodStart}
ORDER BY sfy24__Employee__r.Name, sfy24__PlannedStart__c
LIMIT 2000
```

`{periodStart}` and `{periodEnd}` are UTC date-times of the period boundaries in the user's time zone (for Monday 8 to Sunday 14 December in Brussels: `2026-12-07T23:00:00Z` and `2026-12-14T23:00:00Z`). Do not use a date literal such as `LAST_WEEK` here: records that start before the period are missed.

```sql
-- fields: sfy24__EmployeeTeam__c, sfy24__Employee__c
SELECT sfy24__Employee__c, sfy24__Employee__r.Name, sfy24__CapacityRenewableDaily__c, sfy24__Employee__r.sfy24__CapacityRenewableDaily__c,
       sfy24__Employee__r.sfy24__WorkscheduleMondayMin__c, sfy24__Employee__r.sfy24__WorkscheduleTuesdayMin__c,
       sfy24__Employee__r.sfy24__WorkscheduleWednesdayMin__c, sfy24__Employee__r.sfy24__WorkscheduleThursdayMin__c,
       sfy24__Employee__r.sfy24__WorkscheduleFridayMin__c, sfy24__Employee__r.sfy24__WorkscheduleSaturdayMin__c,
       sfy24__Employee__r.sfy24__WorkscheduleSundayMin__c
FROM sfy24__EmployeeTeam__c
WHERE sfy24__Team__c = '{teamId}'
ORDER BY sfy24__Employee__r.Name
```

If the work schedule fields return `INVALID_FIELD`, drop them and continue with planning and capacity.

```sql
-- fields: sfy24__Company_Time_Off__c
SELECT sfy24__Date__c FROM sfy24__Company_Time_Off__c WHERE sfy24__Date__c = {period}
```

# Schedule4MTO capacity recipes

Conventions: `{teamId}` / `{employeeId}` come from [identity.md](../../../shared/identity.md). `{periodStart}` / `{periodEnd}` are the period boundaries in the user's time zone, written in UTC; `{period}` is a SOQL date literal. All objects and fields carry the `sfy24__` prefix. Remove the `-- fields` comment line before running. Planning records can span several days, so periods are an overlap test (see [soql-conventions.md](../../../shared/soql-conventions.md)).

Index: 1 who is available · 2 absences of an employee or team · 3 team capacity load.

### 1. Who is available

**Ask like:** "who is available on team Welding this week" · "is John Dory available tomorrow" · "who can I plan on Friday"
**Inputs:** `{teamId}` (or `{employeeId}`), `{periodStart}`, `{periodEnd}`; default this week
**SOQL (members):** `teams-skills` recipe 1.
**SOQL (planned work in the period):**
```sql
-- fields: sfy24__EmployeePlanning__c, sfy24__EmployeeTeam__c
SELECT sfy24__Employee__c, sfy24__Employee__r.Name, sfy24__PlannedStart__c, sfy24__PlannedEnd__c, sfy24__DurationMinutes__c
FROM sfy24__EmployeePlanning__c
WHERE sfy24__Type__c = 'DEFAULT'
  AND sfy24__Employee__c IN (SELECT sfy24__Employee__c FROM sfy24__EmployeeTeam__c WHERE sfy24__Team__c = '{teamId}')
  AND sfy24__PlannedStart__c < {periodEnd} AND sfy24__PlannedEnd__c > {periodStart}
ORDER BY sfy24__Employee__r.Name, sfy24__PlannedStart__c
LIMIT 2000
```
**SOQL (absences in the period):**
```sql
-- fields: sfy24__EmployeePlanning__c, sfy24__EmployeeTeam__c
SELECT sfy24__Employee__c, sfy24__Employee__r.Name, sfy24__PlannedStart__c, sfy24__PlannedEnd__c
FROM sfy24__EmployeePlanning__c
WHERE sfy24__Type__c IN ('VACATION', 'SICKNESS', 'OTHER')
  AND sfy24__Employee__c IN (SELECT sfy24__Employee__c FROM sfy24__EmployeeTeam__c WHERE sfy24__Team__c = '{teamId}')
  AND sfy24__PlannedStart__c < {periodEnd} AND sfy24__PlannedEnd__c > {periodStart}
ORDER BY sfy24__Employee__r.Name, sfy24__PlannedStart__c
LIMIT 2000
```
**Present as:** per member, one of:
- **Available**: a planned-work record covers the period or the asked day, and no absence.
- **Partly available**: available, but an absence covers part of the period: "Emma Stone (not available Tue 9 – Wed 10 Dec)".
- **Not available**: an absence covers the whole period.
- **Not planned**: no planning record in the period. List these separately; do not call them available or unavailable.
Headline: "4 of 6 members of Welding are available this week." Then a table Employee, Status, Planned hours, Absent (from – to). Never show the type of absence ([absences.md](../../../shared/absences.md)).
**Notes:** when the team has no planning records at all, say planning is not used for this team and fall back to the work schedule ([expected-hours.md](../../../shared/expected-hours.md)) plus absences: a member is available on a day with scheduled minutes and no absence. Company days off (`sfy24__Company_Time_Off__c`) make everyone unavailable that day. Registering an absence ("John called in sick") is a change: show John's planning and see [read-only.md](../../../shared/read-only.md).

### 2. Absences of an employee or team

**Ask like:** "when is Jan Peeters on leave" · "who of my team is absent next week" · "vacation of team Assembly this month"
**Inputs:** `{employeeId}` or `{teamId}`, `{period}` (for the future use `NEXT_WEEK`, `NEXT_MONTH`)
**SOQL (recorded time off, employee):**
```sql
-- fields: sfy24__Time_Off__c
SELECT sfy24__Employee__r.Name, sfy24__Status__c, sfy24__Date__c, sfy24__Start_Date__c,
       sfy24__End_Date__c, sfy24__Duration_Minutes__c, sfy24__Scheduled_Minutes__c
FROM sfy24__Time_Off__c
WHERE sfy24__Employee__c = '{employeeId}' AND (sfy24__Date__c = {period} OR sfy24__Start_Date__c = {period})
ORDER BY sfy24__Start_Date__c
LIMIT 200
```
**SOQL (recorded time off, team):**
```sql
-- fields: sfy24__Time_Off__c, sfy24__EmployeeTeam__c
SELECT sfy24__Employee__r.Name, sfy24__Status__c, sfy24__Date__c, sfy24__Start_Date__c,
       sfy24__End_Date__c, sfy24__Duration_Minutes__c
FROM sfy24__Time_Off__c
WHERE sfy24__Employee__c IN (SELECT sfy24__Employee__c FROM sfy24__EmployeeTeam__c WHERE sfy24__Team__c = '{teamId}')
  AND (sfy24__Date__c = {period} OR sfy24__Start_Date__c = {period})
ORDER BY sfy24__Start_Date__c
LIMIT 200
```
**SOQL (planned absences from employee planning, team):**
```sql
-- fields: sfy24__EmployeePlanning__c, sfy24__EmployeeTeam__c
SELECT sfy24__Employee__r.Name, sfy24__PlannedStart__c, sfy24__PlannedEnd__c, sfy24__DurationMinutes__c
FROM sfy24__EmployeePlanning__c
WHERE sfy24__Type__c IN ('VACATION', 'SICKNESS', 'OTHER')
  AND sfy24__PlannedStart__c < {periodEnd} AND sfy24__PlannedEnd__c > {periodStart}
  AND sfy24__Employee__c IN (SELECT sfy24__Employee__c FROM sfy24__EmployeeTeam__c WHERE sfy24__Team__c = '{teamId}')
ORDER BY sfy24__PlannedStart__c, sfy24__Employee__r.Name
LIMIT 200
```
**Present as:** columns Employee, From, To (or Date), Minutes converted to days or hours, Status. Group by employee for a team. Never show or guess the type of absence: "who is sick" is answered with who is absent ([absences.md](../../../shared/absences.md)).
**Notes:** `Status__c` of `Time_Off__c` is free text: show it as stored and do not filter on a guessed value. Its `Type__c` holds the reason: never select or filter it. Which of `Date__c` or `Start_Date__c`/`End_Date__c` is filled depends on the integration, hence the OR. Company-wide days: `SELECT sfy24__Date__c FROM sfy24__Company_Time_Off__c WHERE sfy24__Date__c = {period}`. `sfy24__Time_Off__c` does not exist in every version: if the query fails with `INVALID_TYPE`, use only Employee Planning and say so. Run the planning query as well when the time-off table is empty and say which source answered. Filter planning on `PlannedStart__c`/`PlannedEnd__c`: `Date__c` is usually empty.

### 3. Team capacity load

**Ask like:** "is team Assembly overloaded next week" · "capacity of my team" · "which teams are over capacity" · "team capacity problems"
**Inputs:** optional `{teamId}`, `{period}` (default `NEXT_N_DAYS:14`)
**SOQL:**
```sql
-- fields: sfy24__SchedMtoTeamCapacity__c
SELECT sfy24__Team__r.Name, sfy24__Date__c, sfy24__Original_Capacity__c, sfy24__Available_Capacity__c,
       sfy24__Required_Capacity__c, sfy24__Capacity__c
FROM sfy24__SchedMtoTeamCapacity__c
WHERE sfy24__Date__c = {period} AND sfy24__Team__c = '{teamId}'
ORDER BY sfy24__Date__c
LIMIT 200
```
**Present as:** columns Day, Available h, Required h, Load % (`Capacity__c`); minutes / 60. Flag load above 80 % as a warning and above 100 % as over capacity. Headline: "Assembly is over capacity on 3 of the next 10 working days (highest 140 % on Tue 23 Dec)."
**Notes:** only with the Scheduling for MTO package ([org-capability.md](../../../shared/org-capability.md)). Without a team, replace the team filter by `sfy24__Capacity__c > 80` to list every team day at risk. Available capacity already takes absences into account (`Original_Capacity__c` is before absences). Orders flagged with a capacity problem: `production-orders` recipe 15.

